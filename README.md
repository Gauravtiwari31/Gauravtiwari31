<!-- Sections between start/end markers are written by scripts/build.py. Edit projects.json to change them. -->

<!-- hero:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" alt="Gaurav Tiwari. 50 requests race for one seat: request 43 gets it, 49 are refused." width="100%">
</picture>
<!-- hero:end -->

Backend and distributed-systems engineer. I build services that stay correct under concurrency: invariants enforced in Postgres, idempotent APIs, payment sagas, transactional outboxes, and tests that prove the race is handled.

B.Tech Electronics Engineering, RGIPT (2028) · CS Minor, IIT Mandi · Co-Head, IEEE Student Branch, RGIPT

[LinkedIn](https://www.linkedin.com/in/gaurav-tiwari-31082005gt/) · [Portfolio](https://portfolio-c5yw.vercel.app) · [Email](mailto:gauravt9431@gmail.com)

<!-- stats:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" alt="demos online: 11, PRs merged: 10, Golder stars: 29, seats oversold: 0" width="100%">
</picture>
<!-- stats:end -->

## Selected work

<!-- work:start -->
| Project | The hard part | Stack |
|---|---|---|
| [**Golder**](https://github.com/Gauravtiwari31/golder)<br>[download ↗](https://github.com/Gauravtiwari31/golder/releases/latest) | Your own Telegram account as an encrypted drive. Files are split into 32 MB pieces and sealed with AES-256-GCM on the device. The channel is an append-only log, so a half-finished upload never shows up as a file and a lost index rebuilds itself. | Python, WebDAV, rclone, SQLite, Android |
| [**Lastseat**](https://github.com/Gauravtiwari31/Race-proof)<br>[live ↗](https://lastseat-b4mi.onrender.com) | 50 people hit Join on one last seat and exactly one wins. Every rule is enforced by Postgres in one transaction: conditional `UPDATE`, idempotency keys with savepoints, SSE from a transactional outbox with `NOTIFY` fan-out. Runs as 2 API replicas behind Caddy, with load, chaos and query-plan reports. | TypeScript, Fastify, PostgreSQL, Docker |
| [**Writ**](https://github.com/Gauravtiwari31/writ) | Passkey-signed spending limits for AI agents. Every payment runs a two-key saga on PayPal (policy, authorize, independent verify, capture or void) with recovery, and each purchase gets a hash-chained evidence record used to answer disputes. | TypeScript monorepo, Fastify, Next.js, PostgreSQL |
| [**NabhSetu**](https://github.com/Gauravtiwari31/NabhSetu)<br>[live ↗](https://nabhsetu-tarang-frontend.onrender.com) | Near-real-time airfare price index for India (SIH 2026). Compliance gate before any collector, scheduler and workers on a Postgres job queue, immutable observations with SHA-256 provenance, versioned index series served over an authenticated `/v1` API. | Python, FastAPI, PostgreSQL / TimescaleDB, Playwright, Docker |
| [**Countersign**](https://github.com/Gauravtiwari31/CounterSign)<br>[live ↗](https://countersign.notwork.world) | Brand-compliance engine: deterministic rules in ~6 ms, hybrid retrieval (Postgres full-text + pgvector fused with RRF), cited quotes verified in code, role-gated review with a tamper-evident audit trail. | Python, FastAPI, PostgreSQL, pgvector, Docker |
| [**Gatekeeper**](https://github.com/Gauravtiwari31/caspian-gatekeeper) | Human-approval service for autonomous agents: risk-scores an action, then escalates across Telegram, Discord and email until a human answers, and reports who decided where. | Python, FastAPI |
| [**Entity resolution, ML Challenge 2026**](https://github.com/Gauravtiwari31/Ship_It_Friday_amazon_MLC_26) | Rank 344 of 29,000+ teams. Blocking, learned retrieval and cascaded LightGBM + cross-encoder matching; macro F0.5 0.987. | Python, LightGBM, AWS |
<!-- work:end -->

## More projects

<!-- more:start -->
- [**Triage**](https://github.com/Gauravtiwari31/triage): incident management and a public status page · [live ↗](https://triage-dc69.onrender.com)
- [**DoAll**](https://github.com/Gauravtiwari31/DoAll): to-do app, NestJS + MongoDB API, React Native · [live ↗](https://doall.notwork.world)
- [**SyllabusOS**](https://github.com/Gauravtiwari31/SyllabusOS): study planner on Postgres + Prisma · [live ↗](https://syllabus-os-gh-cc.vercel.app)
- [**HiperPulse**](https://github.com/Gauravtiwari31/HiperPulse): heart rate from an ordinary camera · [live ↗](https://hiperpulse-mhj6j.ondigitalocean.app)
- [**CalSci**](https://github.com/Gauravtiwari31/CalSci): offline scientific calculator and CAS · [live ↗](https://calsci.gauravt9431.workers.dev)
- [**Nirnay**](https://github.com/Gauravtiwari31/Nirnay): PID tuning bench that AI agents can read · [live ↗](https://gauravtiwari31.github.io/Nirnay/)
- [**Airwave**](https://github.com/Gauravtiwari31/airwave): YouTube release bot on Cloudflare Workers · [live ↗](https://airwave.gauravt9431.workers.dev)
- [**Except Mummy**](https://github.com/Gauravtiwari31/except-mummy): a browser game about not looking at your phone · [live ↗](https://play.notwork.world)
- [**Network Security Framework**](https://github.com/Gauravtiwari31/AI-Powered-Network-Security-Framework): 7-layer packet inspection on Linux and Windows
<!-- more:end -->

## Open source

- **gateweavehq/status:** 4 merged fixes, including readable amber text in light mode, the slow-check threshold and a clean 500 on bad config
- **othorai/othor-ai:** merged a fix so the demo finds its sample databases outside Docker
- **tldr-pages/tldr:** 4 merged pages (`kubectl-krew`, `duff`, `httrack`, `niri`)
- **TryCaspian/caspian-sdk:** merged TypeScript auto-reply example
- **typeorm/typeorm:** open PRs on eager-relation preloading, column-length change data loss ([#3357](https://github.com/typeorm/typeorm/issues/3357)) and entity loading

## Experience

- **Technical Project Manager Intern, Neeyat AI** (Mar – Apr 2026): KickLoad, an AI-driven load-testing platform built on an MCP server.
- **Gameplay Programmer Intern, Aurelio Game Studio** (May – Jun 2026): event-driven gameplay systems in Unity / C#.

## Stack

- **Languages:** Python, TypeScript, C++, SQL
- **Backend:** FastAPI, Fastify, NestJS, Express
- **Data:** PostgreSQL, pgvector, TimescaleDB, MongoDB, Redis
- **Infra:** Docker, Caddy, Prometheus, Grafana, GitHub Actions, AWS, Render, Vercel

<!-- checked:start -->
<sub>Once a day a script re-runs the race above and tests every live link. Last run: 1 January 2027, won by request #43. A link that stops working is dropped until it comes back. [How it works](scripts/build.py)</sub>
<!-- checked:end -->
