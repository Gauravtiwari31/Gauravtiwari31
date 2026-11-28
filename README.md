# Gaurav Tiwari

Backend and distributed-systems engineer. I build services that stay correct under concurrency: invariants enforced in Postgres, idempotent APIs, payment sagas, transactional outboxes, and tests that prove the race is handled.

B.Tech Electronics Engineering, RGIPT (2028) · CS Minor, IIT Mandi · Co-Head, IEEE Student Branch, RGIPT

[LinkedIn](https://www.linkedin.com/in/gaurav-tiwari-31082005gt/) · [Portfolio](https://portfolio-c5yw.vercel.app) · [Email](mailto:gauravt9431@gmail.com)

---

## Selected work

| Project | The hard part | Stack |
|---|---|---|
| [**Lastseat**](https://github.com/Gauravtiwari31/Race-proof) | 50 people hit Join on one last seat and exactly one wins. Every rule is enforced by Postgres in one transaction: conditional `UPDATE`, idempotency keys with savepoints, SSE from a transactional outbox with `NOTIFY` fan-out. Runs as 2 API replicas behind Caddy, with load, chaos and query-plan reports and Prometheus + Grafana. | TypeScript, Fastify, PostgreSQL, Docker |
| [**Writ**](https://github.com/Gauravtiwari31/writ) | Passkey-signed spending limits for AI agents. Every payment runs a two-key saga on PayPal (policy, authorize, independent verify, capture or void) with recovery, and each purchase gets a hash-chained evidence record used to answer disputes. | TypeScript monorepo, Fastify, Next.js, PostgreSQL |
| [**NabhSetu**](https://github.com/Gauravtiwari31/NabhSetu) | Near-real-time airfare price index for India (SIH 2026). Compliance gate before any collector, scheduler and workers on a Postgres job queue, immutable observations with SHA-256 provenance, versioned index series served over an authenticated `/v1` API. | Python, FastAPI, PostgreSQL / TimescaleDB, Playwright, Docker |
| [**Countersign**](https://github.com/Gauravtiwari31/CounterSign) | Brand-compliance engine: deterministic rules in ~6 ms, hybrid retrieval (Postgres full-text + pgvector fused with RRF), cited quotes verified in code, role-gated review with a tamper-evident audit trail. | Python, FastAPI, PostgreSQL, pgvector, Docker, CI |
| [**Gatekeeper**](https://github.com/Gauravtiwari31/caspian-gatekeeper) | Human-approval service for autonomous agents: risk-scores an action, then escalates across Telegram, Discord and email until a human answers, and reports who decided where. | Python, FastAPI |
| [**Entity resolution, ML Challenge 2026**](https://github.com/Gauravtiwari31/Ship_It_Friday_amazon_MLC_26) | Rank 334 of ~29k. Blocking, learned retrieval and cascaded LightGBM + cross-encoder matching; macro F0.5 0.987. | Python, LightGBM, AWS |

More: [DoAll](https://github.com/Gauravtiwari31/DoAll) (NestJS + MongoDB API, React Native app) · [SyllabusOS](https://github.com/Gauravtiwari31/SyllabusOS) (Postgres + Prisma, deterministic study engine) · [Network Security Framework](https://github.com/Gauravtiwari31/AI-Powered-Network-Security-Framework) (7-layer packet inspection, NetfilterQueue / WinDivert)

## Open source

- **tldr-pages/tldr:** 4 merged pages (`kubectl-krew`, `duff`, `httrack`, `niri`)
- **TryCaspian/caspian-sdk:** merged TypeScript auto-reply example
- **typeorm/typeorm:** open PRs on eager-relation preloading, column-length change data loss (#3357) and entity loading

## Experience

- **Technical Project Manager Intern, Neeyat AI** (Mar – Apr 2026): KickLoad, an AI-driven load-testing platform built on an MCP server.
- **Gameplay Programmer Intern, Aurelio Game Studio** (May – Jun 2026): event-driven gameplay systems in Unity / C#.

## Stack

**Languages:** Python, TypeScript, C++, SQL
**Backend:** FastAPI, Fastify, NestJS, Express
**Data:** PostgreSQL, pgvector, TimescaleDB, MongoDB, Redis
**Infra:** Docker, Caddy, Prometheus, Grafana, GitHub Actions, AWS, Render, Vercel
