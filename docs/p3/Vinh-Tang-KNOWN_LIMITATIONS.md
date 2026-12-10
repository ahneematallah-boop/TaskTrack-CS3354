# Known Limitations (Ultra-Compact)

| ID | Issue | Impact | Fix | Effort |
|----|-------|--------|-----|--------|
| **L-1** | No auth (single-user) | Multi-user data exposed | Add OAuth2/JWT, user endpoints | 8–12h |
| **L-2** | Incomplete XSS protection | Stored XSS via titles | Audit renders, add CSP | 4–6h |
| **L-3** | No password hashing | Multi-user insecure | Add bcrypt/Argon2 | 3–4h |
| **L-4** | No perf testing (200+ items) | UI freezes, slow | Load test, optimize DOM | 6–8h |
| **L-5** | Dashboard not guaranteed refresh | Stale data shown | Event-based updates | 3–5h |
| **L-6** | No backend input validation | 500 errors, DoS | Add validation, error handling | 2–3h |
| **L-7** | No frontend form validation | Blank fields saved | Client-side validation | 2–3h |
| **L-8** | No mobile testing | Unusable on phones | Add media queries, test | 4–6h |
| **L-9** | No usability testing | Confusing workflows | Gather feedback, iterate | 8–12h |
| **L-10–13** | Real-time, DB abstraction, frontend refactor, logging | Various | Various | 33–45h |
| **L-14–18** | Export, bulk ops, templates, docs, help | Low priority | — | 9–15h |

## Decision Points

| D-1 | Single-user MVP or multi-user platform? | Auth scope, timeline |
| D-2 | Account registration: admin/self-service/institutional? | Auth design |
| D-3 | Data retention & privacy rules? | DB design, compliance |
| D-4 | Real-time sync: polling/WebSocket/hybrid? | Load, UX, cost |

## By Severity

| Level | Count | Effort | Blocks |
|-------|-------|--------|--------|
| **Critical** (L-1–3) | 3 | 15–22h | Multi-user |
| **High** (L-4–9) | 7 | 29–43h | v1.0 release |
| **Medium** (L-10–13) | 4 | 33–45h | v1.1+ |
| **Low** (L-14–18) | 5 | 9–15h | Nice-to-have |

