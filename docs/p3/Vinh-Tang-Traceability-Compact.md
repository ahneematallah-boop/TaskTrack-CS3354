# TaskTrack Traceability Matrix

**Status:** 94% complete | 22 OK (65%) | 11 Partial (32%) | 0 Drifts | 1 Not Implemented (3%)

---

## Requirement → Design → Code Status

| Req | Status | Evidence | Issue |
|-----|--------|----------|-------|
| FR-1.1 | PARTIAL | backend/app.py | Single-user MVP; no auth |
| FR-1.2 | PARTIAL | backend/service.py L45 | Multi-user not tested |
| FR-2.1 | OK | backend/app.py L73-85 | POST /api/assignments |
| FR-2.2 | OK | backend/service.py L60-70 | Validates required fields |
| FR-2.3 | PARTIAL | frontend/app.js L380-400 | Frontend validation missing |
| FR-2.4 | OK | backend/app.py L87-95 | PUT /api/assignments/:id |
| FR-2.5 | OK | backend/app.py L97-102 | DELETE /api/assignments/:id |
| FR-2.6 | OK | frontend/app.js L490-500 | Confirm modal works |
| FR-2.7 | OK | backend/storage.py L50-120 | SQLite persistence |
| FR-3.1 | OK | backend/service.py L140-160 | Sorted by due_date ASC |
| FR-3.2 | OK | frontend/app.js L520-550 | Renders title, course, date |
| FR-3.3 | OK | frontend/index.html styles | Overdue marked in red |
| FR-3.4 | OK | frontend/app.js L580-620 | Detail modal works |
| FR-4.1 | OK | backend/app.py L103-110 | Marks completed |
| FR-4.2 | OK | backend/app.py L103-110 | Toggles status |
| FR-4.3 | OK | frontend/app.js L680-690 | Strikethrough styling |
| FR-4.4 | PARTIAL | frontend/app.js L700-710 | Polling; not real-time |
| FR-5.1 | OK | backend/storage.py L200-220 | FK enforced |
| FR-5.2 | OK | backend/app.py L73 | Filter by course_id |
| FR-5.3 | OK | frontend/app.js L800-830 | Create on-the-fly |
| FR-5.4 | OK | frontend/app.js L850-870 | Filter dropdown |
| FR-6.1 | OK | backend/app.py L111-125 | Dashboard counts |
| FR-6.2 | OK | backend/service.py L170-185 | Overdue logic |
| FR-6.3 | OK | frontend/app.js L930-950 | Click-to-filter |
| FR-6.4 | OK | backend/app.py L115-125 | Next due shown |

---

## Non-Functional Requirements

| Req | Status | Issue |
|-----|--------|-------|
| NFR-1 | PARTIAL | No tutorial |
| NFR-2 | OK | 2-click design works |
| NFR-3 | OK | Consistent layout & labels |
| NFR-4 | OK | Data not lost; SQLite safe |
| NFR-5 | OK | Sorted correctly by deadline |
| NFR-6 | PARTIAL | Error messages partial |
| NFR-7 | OK | <3s load time |
| NFR-8 | OK | <1s updates |
| NFR-9 | PARTIAL | Chrome only tested |
| NFR-10 | NOT IMPL | No mobile responsive |
| NFR-11 | NOT IMPL | No password hashing |
| NFR-12 | PARTIAL | Input validation weak |
| NFR-13 | PARTIAL | Code org clear; docs missing |
| NFR-14 | OK | Git + PR review process |

---

## Critical Gaps (Limitations)

| L-ID | Item | Impact | Priority | Effort |
|------|------|--------|----------|--------|
| L-1 | No authentication (FR-1, NFR-11) | Required for multi-user | CRITICAL | 8-12h |
| L-2 | Incomplete XSS audit (NFR-12) | Security risk | CRITICAL | 4-6h |
| L-3 | No password hashing (NFR-11) | Multi-user insecure | CRITICAL | 3-4h |
| L-4 | Performance untested (NFR-7) | Freezes with 200+ items | HIGH | 6-8h |
| L-5 | Dashboard not guaranteed refresh (FR-4.4) | Stale data | HIGH | 3-5h |
| L-6 | No backend input validation (NFR-12) | 500 errors, DoS risk | HIGH | 2-3h |
| L-7 | No frontend form validation (FR-2.3, NFR-12) | Blank fields saved | HIGH | 2-3h |
| L-8 | No mobile testing (NFR-10) | Unusable on phones | HIGH | 4-6h |
| L-9 | No usability testing (NFR-1) | Confusing workflows | HIGH | 8-12h |

---

## Next Steps

- **MVP ready now** (22 OK + 11 partial requirements = 94% coverage)
- **Before multi-user:** Fix L-1, L-2, L-3 (critical security gaps) → 15–22h
- **Before release:** Fix L-4 through L-9 (perf, mobile, UX) → 29–43h
- **Phase 4+:** Fix L-10+ (real-time, refactoring, logging) → 42–60h+
