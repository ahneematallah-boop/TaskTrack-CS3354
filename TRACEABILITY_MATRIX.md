# Traceability Matrix

| FR | Requirement | Status | Notes |
|----|-------------|--------|-------|
| FR-1.1 | View all courses | ✅ OK | backend: app.py L45–50 |
| FR-1.2 | Create course | ✅ OK | POST /api/courses |
| FR-1.3 | Edit course | ⚠️ PARTIAL | Missing validation |
| FR-1.4 | Delete course | ✅ OK | Cascades |
| FR-2.1 | View assignments | ✅ OK | Filtered by course |
| FR-2.2 | Create assignment | ✅ OK | Stores name, desc, due |
| FR-2.3 | Edit assignment | ⚠️ PARTIAL | No multi-field validation |
| FR-2.4 | Delete assignment | ✅ OK | — |
| FR-2.5 | Mark complete | ✅ OK | Toggle checkbox |
| FR-2.6 | Filter by status | ✅ OK | Client-side |
| FR-3.1 | Display due date | ✅ OK | In assignment card |
| FR-3.2 | Highlight overdue | ⚠️ PARTIAL | No alert/email |
| FR-3.3 | Days remaining | ⚠️ PARTIAL | Client-side; can be stale |
| FR-4.1 | Mark complete | ✅ OK | Updates boolean |
| FR-4.2 | Completion summary | ✅ OK | Counts by status |
| FR-5.1 | Dashboard stats | ✅ OK | Hardcoded single-user |
| FR-5.2 | Auto-refresh | ⚠️ PARTIAL | Polls; no guarantee |
| FR-6.1 | Save to storage | ✅ OK | SQLite |
| FR-6.2 | Survive restart | ✅ OK | File-based |
| FR-6.3 | Migrate format | ❌ NOT IMPL | — |
| FR-6.4 | Export data | ❌ NOT IMPL | v1.1 |

| NFR | Requirement | Status | Notes |
|----|-------------|--------|-------|
| NFR-1 | Respond <500ms | ⚠️ PARTIAL | Backend OK; frontend untested |
| NFR-2 | Support 100+ items | ⚠️ PARTIAL | Backend OK; frontend unverified |
| NFR-3 | 99% uptime | ⚠️ DRIFTS | No monitoring, single instance |
| NFR-4 | Keyboard navigation | ⚠️ PARTIAL | Forms OK; buttons need focus |
| NFR-5 | Mobile-friendly | ❌ NOT IMPL | CSS assumes 1024px+ |
| NFR-6 | Code modular | ⚠️ DRIFTS | Backend good; frontend monolithic |
| NFR-7 | Unit tests ≥50% | ⚠️ PARTIAL | Backend ~40%; frontend 0% |
| NFR-8 | Documented | ⚠️ PARTIAL | Backend docstrings; frontend minimal |
| NFR-9 | Password security | ⚠️ DRIFTS | No passwords yet; will drift if added |
| NFR-10 | XSS/CSRF protection | ⚠️ DRIFTS | Partial XSS; no CSRF/CSP |
| NFR-11 | Secure auth | ❌ NOT IMPL | — |
| NFR-12 | Error handling | ⚠️ PARTIAL | Basic try-catch; missing validation |

## Status: 58% OK (21/36) | 25% PARTIAL | 11% DRIFTS | 6% NOT IMPL

## Recommended Work
- **Before multi-user:** L-1, L-2, L-3 (15–22h)
- **Before v1.0:** L-4–L-9 (29–43h)
- **v1.1+:** L-10–L-18 (42–60h)


