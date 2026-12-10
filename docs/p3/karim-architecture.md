# P3 architecture: component inventory and deviations

**Owner:** Ittehadul Karim. **Date:** 10 December 2026.
**Feeds report sections:** 3.2 Component inventory and 3.3 Deviations from the approved design.
**Decision record:** [ADR-001](../adr/ADR-001-layered-architecture.md). **Architecture view:** [architecture.md](../architecture.md).

## 3.2 Component inventory

One row per component in the P2 component view ([diagram](../../diagrams/architecture.png)).

| Component | What it does | Where the code is | State |
| --- | --- | --- | --- |
| Browser interface | Dashboard, assignment list, course list and assignment form; renders all student text with `textContent` | `frontend/index.html`, `frontend/app.js`, `frontend/style.css` | Complete |
| API client | The single `api()` function; every request goes to a relative `/api` URL | `frontend/app.js` (`api`) | Complete |
| Local dev proxy | Serves the frontend on port 5173 and forwards `/api` to Flask on port 5000 | `frontend/dev_server.py` | Complete |
| HTTP adapter | Routes, JSON envelopes, error-to-status mapping, local host/origin check | `backend/app.py` | Complete |
| Application services | Input validation, deadline policy, overdue rule, filters, sort order, dashboard counts | `backend/service.py` | Complete |
| Data access | All SQL, connection lifecycle, transactions, atomic safe course delete | `backend/storage.py` | Complete (layer made strict in P3) |
| Database | Users, courses and assignments with foreign keys and checks | `data/schema.sql` | Complete |
| Accounts and authentication | Register, sign in, per-user data | None | Not built (FR-1.1, FR-1.2 deferred) |
| Architecture conformance check | Fails CI if a layer rule in ADR-001 is broken | `tests/test_architecture.py` | Complete |

## 3.3 Deviations from the approved design

| What the design said | What the code does | Why, and who decided |
| --- | --- | --- |
| P2 architecture: the data-access layer is the only boundary to SQLite | Until P3, `service.py` issued SQL and two routes in `app.py` (`/api/courses` GET, `/api/health`) queried the database directly | Speed of the P2 build. Found in the P3 review. Karim fixed the code to match the design on 10 December; `tests/test_architecture.py` now prevents a repeat. |
| P2 design: users create accounts and sign in (FR-1.1, FR-1.2) | One logical local owner (`users.id = 1`); no sign-in | Single-user local scope, agreed by the team for P3. The data model keeps `user_id` so accounts can be added. |
| High-level design leaves the technology and timezone open | Flask, SQLite, `America/Chicago`, missing time resolves to 23:59 | Decided in PR #8 (Karim) so deadlines and overdue counts have one rule. |
| Course delete is a generic delete | Course delete runs in one `BEGIN IMMEDIATE` transaction and returns 409 when assignments remain | Prevents orphaned assignments (NFR-4). |

## Verification

Run on commit `karim/p3-layered-architecture`, macOS, Python 3.12, 10 December 2026:

- `python -m unittest discover -s tests -v`: 15 tests, 15 pass (10 backend, 5 architecture).
- Mutation check: SQL added to `service.py` and a direct `storage` call added to `app.py` both made the architecture tests fail. The changes were then removed.
- Live run through the proxy on port 5173: create course, create assignment, complete it, delete a course that still has an assignment (409), delete without confirmation (400), delete assignment (204), delete course (204), dashboard (200).
- `python3 scripts/check_traceability.py`: pass.

## Demo talking point (60 seconds)

Open `backend/app.py` at the `PATCH /api/assignments/<id>/status` route. Follow one click down the layers: the route calls `service.set_status`, which validates the status and calls `storage.set_assignment_status`, which runs the one `UPDATE` in a transaction. Then show `tests/test_architecture.py` rule R1, which fails CI if SQL appears outside `storage.py`.
