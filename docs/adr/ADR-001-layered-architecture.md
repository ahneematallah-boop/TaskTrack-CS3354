# ADR-001: Layered architecture with a local client-server deployment

**Status:** Accepted. Recorded for P3 on 10 December 2026; it records the style the code has followed since PR #8 (8 November 2026).
**Owner:** Ittehadul Karim (architecture).
**Requirements driving the decision:** NFR-13 (front-end, back-end and data layers), NFR-12 (validate all input), NFR-4 and NFR-6 (no lost or silently failed saves), NFR-14 (reviewable changes).

## Context

TaskTrack is a local, single-user assignment tracker. One browser talks to one Flask process, which stores about 200 assignments (NFR-7) in one SQLite file. Every request is a short create/read/update/delete transaction. NFR-13 requires clear front-end, back-end and data layers that any team member can work on.

Before P3, the code claimed this structure but did not hold it: `backend/service.py` issued SQL directly, and two routes in `backend/app.py` queried the database themselves. P3 commit `karim/p3-layered-architecture` moves every SQL statement into `backend/storage.py` and adds a test that enforces the rules below.

## Decision

Use a **strict layered architecture**. Each layer calls only the layer directly below it.

| Layer | Module | Allowed to call |
| --- | --- | --- |
| Presentation | `frontend/index.html`, `frontend/app.js` | The HTTP API, through the single `api()` client |
| HTTP adapter | `backend/app.py` | `backend/service.py`; `storage.initialize` at startup only |
| Application services | `backend/service.py` | `backend/storage.py` repository functions |
| Data access | `backend/storage.py` | SQLite |
| Database | `data/schema.sql`, SQLite file | Nothing |

At deployment level the browser and Flask form a **client-server** pair on `127.0.0.1`. Client-server describes where the two processes run. Layering describes how the code is organized. The two are compatible, and layering is the style this decision chooses.

### Enforced rules

`tests/test_architecture.py` checks these rules in CI on every pull request:

- **R1** SQL text exists only in `backend/storage.py`.
- **R2** `backend/app.py` calls `storage` only to initialize the database.
- **R3** `backend/service.py` never opens a connection and never imports `sqlite3`.
- **R4** Dependencies point downward. Services never import the HTTP layer. Storage never imports services or the HTTP layer.
- **R5** The browser reaches the backend through exactly one `fetch` call, to a relative `/api` URL, and never writes `innerHTML`.

## Alternatives considered

| Style | Why it does not fit TaskTrack | Decision |
| --- | --- | --- |
| Client-server (as the main style) | It correctly describes the two processes, but it says nothing about how the server code is divided. A two-part split leaves validation, deadline rules and SQL in one place, which fails NFR-13. | Kept as the deployment view only |
| Repository (shared data store) | Several independent components sharing one central store fits IDEs and compilers. TaskTrack has one client and one store, so the style adds nothing. Its useful idea, one owner for all data access, is kept inside the data-access layer. | Rejected as the system style |
| Blackboard | Built for problems with no known solution order, where knowledge sources react to a shared state. Every TaskTrack request has a fixed, known sequence. A control component would add complexity with no benefit. | Rejected |
| Pipe and filter | Built for streaming batch transforms. TaskTrack is interactive and transactional: one request reads, validates, writes and answers. Failed saves must roll back (NFR-4, NFR-6), which a filter chain does not model. | Rejected |

## Consequences

- **Benefit:** a schema change touches only `storage.py`. A rule change touches only `service.py`. The demo can show one request crossing each layer.
- **Benefit:** tests can replace one layer. `test_storage_failure_returns_error_and_rolls_back` patches `backend.storage.database` to prove that a storage failure reaches the browser as HTTP 503 (NFR-6).
- **Cost:** a simple read such as listing courses passes through three modules. For 200 records this costs nothing measurable. It is a design choice and has no performance measurement behind it.
- **Cost:** accounts (FR-1.1, FR-1.2) are deferred. Adding them needs an authentication step in the HTTP adapter and an owner filter in every storage query.
