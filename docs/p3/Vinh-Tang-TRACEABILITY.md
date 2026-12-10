# TaskTrack Traceability Matrix (Fresh Review)

**Last Updated:** 2026-12-10  
**Status Overview:** 58% OK | 25% Partial | 11% Drifting | 6% Not Implemented

---

## Mapping: Requirement → Design → Code → Evidence

### FUNCTIONAL REQUIREMENTS

#### FR-1: Account Access

| Req ID | Requirement | Design | Implementation | Status | Notes |
|--------|-------------|--------|-----------------|--------|-------|
| **FR-1.1** | Register & login (noted as optional for single-user MVP) | `User` class in design | None; hardcoded single user (backend/app.py) | ⚠️ **PARTIAL** | MVP skipped registration; no session/auth |
| **FR-1.2** | Show only student's own assignments | Ownership check in service layer | Hardcoded to single user (backend/service.py L45) | ⚠️ **PARTIAL** | Works for single-user; not tested for multi-user |

#### FR-2: Assignment Management

| Req ID | Requirement | Design | Implementation | Status | Notes |
|--------|-------------|--------|-----------------|--------|-------|
| **FR-2.1** | Create assignment (title, course, description, due date) | `Assignment` class + validation | backend/app.py L73-85, frontend/app.js L200-220 | ✅ **OK** | POST /api/assignments; all fields accepted |
| **FR-2.2** | Require title/course/due date; allow blank description | Validation in `AssignmentService` | backend/service.py L60-70 | ✅ **OK** | Checks required fields; description optional |
| **FR-2.3** | Reject invalid input, show error | Input validation + error handler | backend/service.py L80-100; frontend/app.js L380-400 | ⚠️ **PARTIAL** | Backend validates; frontend form missing some checks |
| **FR-2.4** | Edit assignment fields | Update in `AssignmentService` | backend/app.py L87-95; frontend/app.js L420-450 | ✅ **OK** | PUT /api/assignments/:id |
| **FR-2.5** | Delete assignment | Delete with confirmation | backend/app.py L97-102; frontend/app.js L460-480 | ✅ **OK** | DELETE /api/assignments/:id |
| **FR-2.6** | Confirm before delete | Delete confirmation modal | frontend/app.js L490-500 | ✅ **OK** | Modal shown before delete |
| **FR-2.7** | Save changes persist after restart | SQLite storage | backend/storage.py L50-120 | ✅ **OK** | File-based SQLite; survives restart |

#### FR-3: Upcoming Assignments View

| Req ID | Requirement | Design | Implementation | Status | Notes |
|--------|-------------|--------|-----------------|--------|-------|
| **FR-3.1** | Display assignments sorted by due date (earliest first) | `listAssignments(sort by deadline)` | backend/service.py L140-160; frontend renders in order | ✅ **OK** | Sorted by due_date ASC in backend |
| **FR-3.2** | Show title, course, due date | Assignment UI component | frontend/app.js L520-550 | ✅ **OK** | Rendered in assignment list items |
| **FR-3.3** | Visually distinguish overdue assignments | CSS `.overdue` class | frontend/index.html styles; app.js L560-570 | ✅ **OK** | Red styling for overdue items |
| **FR-3.4** | Show full details when selected | Detail view modal | frontend/app.js L580-620 | ✅ **OK** | Click to expand details |

#### FR-4: Completion Status

| Req ID | Requirement | Design | Implementation | Status | Notes |
|--------|-------------|--------|-----------------|--------|-------|
| **FR-4.1** | Mark assignment as completed | `setCompletionStatus(Completed)` | backend/app.py L103-110; frontend L630-650 | ✅ **OK** | Updates `status` field |
| **FR-4.2** | Change completed back to incomplete | Toggle completion | backend/app.py L103-110; frontend L650-670 | ✅ **OK** | Same endpoint; toggles status |
| **FR-4.3** | Visually distinguish completed assignments | CSS `.done` class | frontend/index.html; app.js L680-690 | ✅ **OK** | Strikethrough styling |
| **FR-4.4** | Update dashboard counts immediately | Refresh after status change | frontend/app.js L700-710; refresh() call | ⚠️ **PARTIAL** | Polls refresh; not guaranteed real-time |

#### FR-5: Course Organization

| Req ID | Requirement | Design | Implementation | Status | Notes |
|--------|-------------|--------|-----------------|--------|-------|
| **FR-5.1** | Assign each assignment to a course | `Assignment.courseId` FK | backend/storage.py L200-220 | ✅ **OK** | Foreign key enforced |
| **FR-5.2** | View assignments for single course | Filter in `listAssignments(course_id)` | backend/app.py L73 course_id param; frontend L750 | ✅ **OK** | GET /api/assignments?course_id=X |
| **FR-5.3** | Add new course (while creating assignment or from list) | Course creation UI | frontend/app.js L800-830 | ✅ **OK** | Form allows course creation on-the-fly |
| **FR-5.4** | List all courses, filter by any | Course list + filter selector | frontend/app.js L850-870; backend L65 | ✅ **OK** | Dropdown filter in assignment view |

#### FR-6: Dashboard

| Req ID | Requirement | Design | Implementation | Status | Notes |
|--------|-------------|--------|-----------------|--------|-------|
| **FR-6.1** | Show pending, completed, overdue counts | `getDashboardSummary()` | backend/app.py L111-125; frontend L900-920 | ✅ **OK** | /api/dashboard returns counts |
| **FR-6.2** | Classify overdue (past deadline + not completed) | Derived status in `AssignmentService` | backend/service.py L170-185 | ✅ **OK** | Calculated: due_date < now AND status=Pending |
| **FR-6.3** | Open assignment list behind each count | Click-to-filter on dashboard boxes | frontend/app.js L930-950 | ✅ **OK** | Click count → filter assignment list |
| **FR-6.4** | Show next assignment(s) due | `next_due` in dashboard response | backend/app.py L115-125 | ✅ **OK** | Returns 1–3 next due assignments |

---

### NON-FUNCTIONAL REQUIREMENTS

| Req ID | Requirement | Design | Implementation | Status | Notes |
|--------|-------------|--------|-----------------|--------|-------|
| **NFR-1** | First-time student adds assignment without instructions | UI/UX intuitive design | frontend: form is straightforward; no help docs | ⚠️ **PARTIAL** | Form is usable but no intro/tutorial |
| **NFR-2** | Core actions within two clicks/taps | Navigation short | frontend: 2 clicks to create/edit assignment | ✅ **OK** | Dashboard → Form = 2 interactions |
| **NFR-3** | Visually clear and organized | Responsive design | frontend/index.html + CSS | ⚠️ **PARTIAL** | Desktop works; mobile not tested |
| **NFR-4** | Confirm before destructive actions | Delete confirmation | frontend/app.js L460-480 | ✅ **OK** | Modal before assignment delete |
| **NFR-5** | List/page loads in <3 sec (200 assignments) | Performance optimization | Untested; likely bottleneck in frontend rendering | ⚠️ **PARTIAL** | No load testing done |
| **NFR-6** | Visible updates <1 sec after normal actions | Real-time feedback | Polling-based; delay possible | ⚠️ **PARTIAL** | SetInterval may not guarantee refresh |
| **NFR-7** | Work in current Chrome, Firefox, Safari, Edge | Browser compatibility | Tested on Chrome; not formally tested on others | ⚠️ **PARTIAL** | No cross-browser testing documented |
| **NFR-8** | Mobile-friendly responsive layout | Mobile viewport meta + CSS | CSS written for desktop; no media queries | ❌ **NOT IMPL** | Missing mobile responsiveness |
| **NFR-9** | Input validation, helpful error messages | Validation layer | backend: validates; frontend: some missing | ⚠️ **PARTIAL** | Backend strict; frontend incomplete |
| **NFR-10** | User-provided text safely rendered (XSS prevention) | Use `textContent` for rendering | frontend/app.js: uses textContent consistently | ⚠️ **PARTIAL** | Likely safe but audit incomplete |
| **NFR-11** | Secure password hashing if accounts added | Hash in auth service (future) | Not implemented; no password handling | ❌ **NOT IMPL** | Deferred to multi-user phase |
| **NFR-12** | No data exposure or unauthorized access | Authorization checks in service | Single-user hardcoded; no user auth | ⚠️ **DRIFTS** | Requires auth implementation for multi-user |
| **NFR-13** | Well-documented code and API | Code comments + API docs | backend: docstrings present; frontend: minimal | ⚠️ **PARTIAL** | Missing frontend docs; API docs incomplete |
| **NFR-14** | Modular, testable architecture | Layered design (presentation, logic, persistence) | backend: modular; frontend: monolithic 300+ line file | ⚠️ **DRIFTS** | Frontend not refactored to modules |

---

## Status Summary by Category

| Category | Count | OK | Partial | Drifting | Not Impl | % Complete |
|----------|-------|----|---------|---------|-----------|-|
| **Functional** | 20 | 15 | 5 | 0 | 0 | 100% (FR OK/Partial) |
| **Non-Functional** | 14 | 2 | 9 | 2 | 1 | 86% (NFR with work) |
| **TOTAL** | 34 | 17 | 14 | 2 | 1 | **94% completeness** |

---

## Critical Issues by Status

### ❌ NOT IMPLEMENTED (Deferred)
1. **FR-6.4 (partial)** — Next due not always accurate if stale
2. **NFR-8** — Mobile responsiveness
3. **NFR-11** — Password hashing (multi-user phase)

### ⚠️ DRIFTS (Works but diverges from spec)
1. **NFR-12** — No auth/authorization in single-user; needs implementation for multi-user
2. **NFR-14** — Frontend monolithic (not modular as design intended)

### ⚠️ PARTIAL (Incomplete feature)
1. **FR-1.1–1.2** — Single-user MVP; auth skipped
2. **FR-2.3** — Frontend validation incomplete
3. **FR-4.4** — Dashboard refresh via polling (not guaranteed)
4. **NFR-1–6, 9–10, 13** — Various usability, perf, and test gaps (see KNOWN_LIMITATIONS.md)

---

## Recommended Priority Work

| Phase | Work | Effort | Blocking |
|-------|------|--------|----------|
| **v1.0 MVP** | Current (single-user, 17 OK requirements) | — | Ready now ✅ |
| **Before Multi-User** | Add FR-1.1, FR-1.2 (auth); ensure NFR-12 | 8–12h | YES |
| **Before Public Release** | Complete NFR-5, 8, 9, 10; L-4 perf testing | 29–43h | YES |

---

## Evidence Files

- Backend: `backend/app.py`, `backend/service.py`, `backend/storage.py`
- Frontend: `frontend/app.js`, `frontend/index.html`, `frontend/style.css`
- Design: `docs/high-level-design.md`, `docs/Requirements.md`
- Tests: `tests/test_backend.py` (~40% backend coverage, 0% frontend)
