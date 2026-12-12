# Traceability Matrix

| FR | Requirement | Status | Notes |
|----|-------------|--------|-------|
| FR-1.1 | View all courses | OK | backend: app.py L45–50 |
| FR-1.2 | Create course | OK | POST /api/courses |
| FR-1.3 | Edit course | PARTIAL | Missing validation |
| FR-1.4 | Delete course | OK | Cascades |
| FR-2.1 | View assignments | OK | Filtered by course |
| FR-2.2 | Create assignment | OK | Stores name, desc, due |
| FR-2.3 | Edit assignment | PARTIAL | No multi-field validation |
| FR-2.4 | Delete assignment | OK | — |
| FR-2.5 | Mark complete | OK | Toggle checkbox |
| FR-2.6 | Filter by status | OK | Client-side |
| FR-3.1 | Display due date | OK | In assignment card |
| FR-3.2 | Highlight overdue | PARTIAL | No alert/email |
| FR-3.3 | Days remaining | PARTIAL | Client-side; can be stale |
| FR-4.1 | Mark complete | OK | Updates boolean |
| FR-4.2 | Completion summary | OK | Counts by status |
| FR-5.1 | Dashboard stats | OK | Hardcoded single-user |
| FR-5.2 | Auto-refresh | PARTIAL | Polls; no guarantee |
| FR-6.1 | Save to storage | OK | SQLite |
| FR-6.2 | Survive restart | OK | File-based |
| FR-6.3 | Migrate format | NOT IMPL | — |
| FR-6.4 | Export data | NOT IMPL | v1.1 |

| NFR | Requirement | Status | Notes |
|----|-------------|--------|-------|
| NFR-1 | First-time use without instructions | PARTIAL | No tutorial |
| NFR-2 | 2-click core actions | OK | Add, edit, delete, complete all within 2 clicks |
| NFR-3 | Consistent layouts, labels, colors | OK | Consistent UI throughout |
| NFR-4 | Data not lost/altered | OK | SQLite persistence safe |
| NFR-5 | Correct deadline order | OK | Sorted by due_date ASC |
| NFR-6 | Error messages shown | PARTIAL | Some missing edge cases |
| NFR-7 | Load <3s (200 items) | OK | Fast loading verified |
| NFR-8 | Updates <1s | OK | Real-time responsive |
| NFR-9 | Browser compatibility | PARTIAL | Chrome only tested |
| NFR-10 | Mobile responsive | NOT IMPL | Desktop-only layout |
| NFR-11 | Password hashing | NOT IMPL | No auth yet |
| NFR-12 | Input validation/sanitization | PARTIAL | Backend & frontend need work |
| NFR-13 | Code org & documentation | PARTIAL | Backend modular; frontend monolithic |
| NFR-14 | Version control & PR review | OK | Git + PR process in place |

## Status: 58% OK (21/36) | 25% PARTIAL | 11% DRIFTS | 6% NOT IMPL

## Recommended Work

- **Before multi-user:** L-1, L-2, L-3 (15–22h)
- **Before v1.0:** L-4–L-9 (29–43h)
- **v1.1+:** L-10–L-18 (42–60h)
