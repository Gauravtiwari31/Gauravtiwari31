"""Builds the profile: runs the race, checks every live link and redraws the artwork.

Standard library only. Edit projects.json to change the project lists.

    python scripts/build.py             # check the links, then rebuild
    python scripts/build.py --offline   # rebuild without touching the network
"""

from __future__ import annotations

import datetime as dt
import json
import os
import random
import re
import sqlite3
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USER = "Gauravtiwari31"
RACERS = 50
START = 5000  # ms into the 9 s loop, so the first frame already shows a winner

THEMES = {
    "dark": {"bg": "#000000", "edge": "#2A2A2D", "ink": "#F1F0F6", "mute": "#9C9BA3", "unlit": "#1D1D20", "dot": "#6E6D76", "red": "#FF3B30"},
    "light": {"bg": "#F1F0F6", "edge": "#D5D4DC", "ink": "#1B1C1D", "mute": "#5D5D63", "unlit": "#E1E0E8", "dot": "#9A99A2", "red": "#E2201F"},
}
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

# 5x7 dot-matrix glyphs, one string per row.
GLYPHS = {
    "A": "01110 10001 10001 11111 10001 10001 10001", "G": "01110 10001 10000 10111 10001 10001 01110",
    "I": "01110 00100 00100 00100 00100 00100 01110", "R": "11110 10001 10001 11110 10100 10010 10001",
    "T": "11111 00100 00100 00100 00100 00100 00100", "U": "10001 10001 10001 10001 10001 10001 01110",
    "V": "10001 10001 10001 10001 10001 01010 00100", "W": "10001 10001 10001 10101 10101 11011 10001",
    "0": "01110 10001 10011 10101 11001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00110 01000 10000 11111", "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "00110 01000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00010 01100",
    "/": "00001 00001 00010 00100 01000 10000 10000", " ": "000 000 000 000 000 000 000",
}


def dots(text: str) -> tuple[list[tuple[int, int]], int]:
    """Lit (column, row) positions for a string, and its width in columns."""
    lit, x = [], 0
    for char in text:
        rows = GLYPHS[char].split()
        lit += [(x + c, r) for r, row in enumerate(rows) for c, bit in enumerate(row) if bit == "1"]
        x += len(rows[0]) + 1
    return lit, x - 1


def race() -> tuple[int, int]:
    """Send RACERS threads at a one-seat team at the same moment. Returns the winner and the seats oversold.

    Each thread has its own SQLite connection and runs the conditional UPDATE shown on the banner.
    """
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "race.db"

        def connect():
            return closing(sqlite3.connect(path, timeout=60, isolation_level=None))

        with connect() as db:
            db.execute("CREATE TABLE teams (id INTEGER PRIMARY KEY, member_count INTEGER, max_size INTEGER)")
            db.execute("INSERT INTO teams VALUES (1, 0, 1)")

        gate = threading.Barrier(RACERS)

        def join(request: int) -> tuple[int, int]:
            with connect() as db:
                gate.wait(60)
                update = db.execute("UPDATE teams SET member_count = member_count + 1 WHERE id = ? AND member_count < max_size", (1,))
                return request, update.rowcount

        requests = random.sample(range(1, RACERS + 1), RACERS)  # no request gets a head start
        with ThreadPoolExecutor(RACERS) as pool:
            results = list(pool.map(join, requests))
        with connect() as db:
            members, seats = db.execute("SELECT member_count, max_size FROM teams WHERE id = 1").fetchone()

    winners = [request for request, rows in results if rows == 1]
    if len(winners) != 1:
        raise SystemExit(f"expected one winner, got {winners}")
    return winners[0], members - seats


def hero(theme: str, winner: int) -> str:
    t = THEMES[theme]
    left, top = 40, 42
    lit, width = dots("GAURAV TIWARI")
    pitch = (1000 - 2 * left) / width
    half = pitch / 2
    name = "".join(f'<circle cx="{left + c * pitch + half:.1f}" cy="{top + r * pitch + half:.1f}" r="4.7"/>' for c, r in lit)

    seat_x, seat_y, wall = 872, 244, 800
    rng = random.Random(winner)
    racers = []
    for i in range(RACERS):
        x, y = 52 + (i % 10) * 24, 196 + (i // 10) * 24
        if i + 1 == winner:
            racers.append(f'<circle class="w" cx="{x}" cy="{y}" r="7" style="--x:{seat_x - x}px;--y:{seat_y - y}px"/>')
        else:
            dx = wall - 14 - rng.randint(0, 120) - x
            dy = seat_y + rng.randint(-50, 50) - y
            racers.append(f'<circle class="l" cx="{x}" cy="{y}" r="6" style="--x:{dx}px;--y:{dy}px;animation-delay:{rng.randint(0, 260) - START}ms"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 400" role="img" aria-labelledby="t d">
<title id="t">Gaurav Tiwari</title>
<desc id="d">{RACERS} requests race for one seat. Request {winner} gets it and the other {RACERS - 1} are turned away.</desc>
<defs><pattern id="p" x="{left}" y="{top}" width="{pitch:.4f}" height="{pitch:.4f}" patternUnits="userSpaceOnUse"><circle cx="{half:.3f}" cy="{half:.3f}" r="4.7" fill="{t['unlit']}"/></pattern></defs>
<style>
text{{font-family:{MONO};font-size:19px;fill:{t['mute']}}}
.l{{fill:{t['dot']};opacity:.6;animation:lose 9s infinite cubic-bezier(.4,0,.2,1)}}
.w{{transform-box:fill-box;transform-origin:center;fill:{t['red']};transform:translate(var(--x),var(--y)) scale(1.5);animation:win 9s -{START}ms infinite cubic-bezier(.4,0,.2,1)}}
.r{{animation:show 9s -{START}ms infinite}}
@keyframes lose{{0%,8%{{opacity:1;transform:none}}26%,31%{{opacity:1;transform:translate(var(--x),var(--y))}}46%,90%{{opacity:.6;transform:none}}100%{{opacity:1;transform:none}}}}
@keyframes win{{0%,8%{{fill:{t['dot']};transform:none}}24%{{fill:{t['dot']}}}28%,90%{{fill:{t['red']};opacity:1;transform:translate(var(--x),var(--y)) scale(1.5)}}94%{{fill:{t['red']};opacity:0;transform:translate(var(--x),var(--y)) scale(1.5)}}95%{{fill:{t['dot']};opacity:0;transform:none}}100%{{fill:{t['dot']};opacity:1;transform:none}}}}
@keyframes show{{0%,28%{{opacity:0}}33%,90%{{opacity:1}}94%,100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.l,.w,.r{{animation:none}}}}
</style>
<rect x="1" y="1" width="998" height="398" rx="24" fill="{t['bg']}" stroke="{t['edge']}" stroke-width="2"/>
<rect x="{left}" y="{top}" width="{width * pitch:.1f}" height="{7 * pitch:.1f}" fill="url(#p)"/>
<g fill="{t['ink']}">{name}</g>
<path d="M{wall} 184V304" stroke="{t['mute']}" stroke-width="2" stroke-dasharray="1 9" stroke-linecap="round"/>
<rect x="{seat_x - 26}" y="{seat_y - 26}" width="52" height="52" rx="16" fill="none" stroke="{t['ink']}" stroke-width="3"/>
{''.join(racers)}
<text x="{seat_x}" y="204" text-anchor="middle">1 seat</text>
<text class="r" x="{seat_x}" y="300" text-anchor="middle" style="fill:{t['ink']}">#{winner} wins</text>
<text x="{left}" y="345" style="fill:{t['ink']}">UPDATE teams SET member_count = member_count + 1</text>
<text x="{left}" y="371" style="fill:{t['ink']}">WHERE id = $1 AND member_count &lt; max_size</text>
<text class="r" x="960" y="371" text-anchor="end">1 row updated, {RACERS - 1} refused</text>
</svg>
"""


def tiles(theme: str, stats: list[tuple[str, str, bool]]) -> str:
    t = THEMES[theme]
    gap = 16
    w = (1000 - gap * (len(stats) - 1)) / len(stats)
    out = []
    for i, (value, label, hot) in enumerate(stats):
        x = i * (w + gap)
        lit, _ = dots(value)
        first = min(c for c, _ in lit)
        out.append(f'<rect x="{x + 1:g}" y="1" width="{w - 2:g}" height="158" rx="20" fill="{t["bg"]}" stroke="{t["edge"]}" stroke-width="2"/>')
        out.append(f'<g fill="{t["red"] if hot else t["ink"]}">' + "".join(f'<circle cx="{x + 28 + (c - first) * 7:g}" cy="{36 + r * 8}" r="3.1"/>' for c, r in lit) + "</g>")
        out.append(f'<text x="{x + 24:g}" y="130">{label}</text>')
    label = ", ".join(f"{name}: {value}" for value, name, _ in stats)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 160" role="img" aria-label="{label}">'
        f'<style>text{{font-family:{MONO};font-size:19px;fill:{t["mute"]}}}</style>{"".join(out)}</svg>\n'
    )


def fetch(url: str, timeout: int, token: str | None = None):
    headers = {"User-Agent": "link-checker/1.0"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout)


def is_up(url: str) -> bool:
    """Free hosts sleep when idle, so allow slow starts and a few tries."""
    for attempt in range(3):
        if attempt:
            time.sleep(15)
        try:
            with fetch(url, 90) as response:
                return response.status < 400
        except urllib.error.HTTPError as error:
            if error.code in (404, 410):
                return False
        except OSError:
            pass
    return False


def github(path: str) -> dict:
    with fetch(f"https://api.github.com/{path}", 30, os.environ.get("GITHUB_TOKEN")) as response:
        return json.load(response)


def replace(readme: str, name: str, body: str) -> str:
    pattern = re.compile(rf"(<!-- {name}:start -->\n).*?(\n<!-- {name}:end -->)", re.S)
    updated, count = pattern.subn(lambda m: m[1] + body + m[2], readme)
    if count != 1:
        raise SystemExit(f"README.md needs exactly one {name} section, found {count}")
    return updated


def picture(name: str, alt: str) -> str:
    return (
        "<picture>\n"
        f'  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">\n'
        f'  <img src="assets/{name}-light.svg" alt="{alt}" width="100%">\n'
        "</picture>"
    )


def main() -> None:
    offline = "--offline" in sys.argv
    projects = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    everything = projects["selected"] + projects["more"]
    # "check" is an optional health URL, for sites whose page loads even when the API behind it is down.
    checks = {p["site"]: p.get("check", p["site"]) for p in everything if "site" in p}

    if offline:
        up = dict.fromkeys(checks, True)
    else:
        with ThreadPoolExecutor(16) as pool:
            up = dict(zip(checks, pool.map(is_up, checks.values())))
    for site, ok in up.items():
        print("up  " if ok else "DOWN", site)

    cache = ROOT / "assets" / "stats.json"
    stats = json.loads(cache.read_text(encoding="utf-8"))
    if not offline:
        try:
            stats["merged"] = github(f"search/issues?q=author:{USER}+type:pr+is:merged+-user:{USER}")["total_count"]
            stats["stars"] = github(f"repos/{USER}/golder")["stargazers_count"]
        except (OSError, KeyError, ValueError) as error:  # keep the last numbers if the API is unavailable
            print("GitHub API:", error)
    cache.write_text(json.dumps(stats) + "\n", encoding="utf-8", newline="\n")

    winner, oversold = race()
    demos = [p["site"] for p in everything if "site" in p and p.get("site_label") != "download"]
    board = [
        (str(sum(up[s] for s in demos)), "demos online", False),
        (str(stats["merged"]), "PRs merged", False),
        (str(stats["stars"]), "Golder stars", False),
        (str(oversold), "seats oversold", True),
    ]

    today = dt.datetime.now(dt.timezone.utc).date()
    for theme in THEMES:
        (ROOT / "assets" / f"hero-{theme}.svg").write_text(hero(theme, winner), encoding="utf-8", newline="\n")
        (ROOT / "assets" / f"stats-{theme}.svg").write_text(tiles(theme, board), encoding="utf-8", newline="\n")

    def link(project: dict) -> str:
        site = project.get("site")
        return f"[{project.get('site_label', 'live')} ↗]({site})" if site and up[site] else ""

    def title(project: dict) -> str:
        return f"[**{project['name']}**](https://github.com/{USER}/{project['repo']})"

    rows = ["| Project | The hard part | Stack |", "|---|---|---|"]
    for p in projects["selected"]:
        rows.append(f"| {'<br>'.join(filter(None, [title(p), link(p)]))} | {p['hard_part']} | {p['stack']} |")
    more = [f"- {' · '.join(filter(None, [title(p) + ': ' + p['note'], link(p)]))}" for p in projects["more"]]

    path = ROOT / "README.md"
    readme = path.read_text(encoding="utf-8")
    readme = replace(readme, "hero", picture("hero", f"Gaurav Tiwari. {RACERS} requests race for one seat: request {winner} gets it, {RACERS - 1} are refused."))
    readme = replace(readme, "stats", picture("stats", ", ".join(f"{label}: {value}" for value, label, _ in board)))
    readme = replace(readme, "work", "\n".join(rows))
    readme = replace(readme, "more", "\n".join(more))
    readme = replace(
        readme,
        "checked",
        f"<sub>Once a day a script sends {RACERS} threads at one seat in a SQLite table, using the query above, and tests every live link. "
        f"Last run: {today.day} {today:%B %Y}, won by request #{winner}. "
        "A link that stops working is dropped until it comes back. [How it works](scripts/build.py)</sub>",
    )
    path.write_text(readme, encoding="utf-8", newline="\n")
    print(f"{today}: request #{winner} wins")


if __name__ == "__main__":
    main()
