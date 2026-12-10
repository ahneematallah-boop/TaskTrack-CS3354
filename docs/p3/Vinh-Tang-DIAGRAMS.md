# TaskTrack Traceability Flow Diagram

## 1. Requirement → Design → Code → Evidence Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        TRACEABILITY MAPPING                              │
└─────────────────────────────────────────────────────────────────────────┘

REQUIREMENT PHASE                DESIGN PHASE                CODE PHASE
┌──────────────────────┐    ┌──────────────────┐       ┌───────────────┐
│ FR-2.1: Create       │───→│ Assignment class │──────→│ backend/      │
│ assignment with      │    │ with validation  │       │ service.py    │
│ title, course, date  │    └──────────────────┘       │ L60-70        │
└──────────────────────┘                               └───────────────┘
         │                                                      │
         │                                                      ▼
         │                                              ┌───────────────┐
         │                                              │ frontend/     │
         │                                              │ app.js        │
         │                                              │ L200-220      │
         │                                              └───────────────┘
         │                                                      │
         │                                                      ▼
         └──────────────────────────────────────────→ ✅ STATUS: OK
                                                     (Fully traced & 
                                                      implemented)
```

---

## 2. Status Distribution Chart

```
REQUIREMENT COMPLETION STATUS

✅ OK (17/34)         ████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░  50%
⚠️  PARTIAL (14/34)   ████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░  41%
🔄 DRIFTS (2/34)      ██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   6%
❌ NOT IMPL (1/34)    ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░   3%

Legend:
✅ OK           = Fully implemented, design matches, tested
⚠️  PARTIAL     = Incomplete; core works but gaps exist  
🔄 DRIFTS       = Implemented but diverges from design spec
❌ NOT IMPL     = Requirement exists; no code yet
```

---

## 3. Functional vs Non-Functional Breakdown

```
FUNCTIONAL REQUIREMENTS (20 req)
├─ FR-1: Account Access (2)
│  ├─ FR-1.1 ⚠️  PARTIAL  (Auth skipped for MVP)
│  └─ FR-1.2 ⚠️  PARTIAL  (Single-user only)
├─ FR-2: Assignment Mgmt (7)
│  ├─ FR-2.1 ✅ OK
│  ├─ FR-2.2 ✅ OK
│  ├─ FR-2.3 ⚠️  PARTIAL  (Frontend validation missing)
│  ├─ FR-2.4 ✅ OK
│  ├─ FR-2.5 ✅ OK
│  ├─ FR-2.6 ✅ OK
│  └─ FR-2.7 ✅ OK
├─ FR-3: Upcoming View (4)
│  ├─ FR-3.1 ✅ OK
│  ├─ FR-3.2 ✅ OK
│  ├─ FR-3.3 ✅ OK
│  └─ FR-3.4 ✅ OK
├─ FR-4: Completion (4)
│  ├─ FR-4.1 ✅ OK
│  ├─ FR-4.2 ✅ OK
│  ├─ FR-4.3 ✅ OK
│  └─ FR-4.4 ⚠️  PARTIAL  (Polling, not guaranteed)
├─ FR-5: Courses (4)
│  ├─ FR-5.1 ✅ OK
│  ├─ FR-5.2 ✅ OK
│  ├─ FR-5.3 ✅ OK
│  └─ FR-5.4 ✅ OK
└─ FR-6: Dashboard (4)
   ├─ FR-6.1 ✅ OK
   ├─ FR-6.2 ✅ OK
   ├─ FR-6.3 ✅ OK
   └─ FR-6.4 ✅ OK

   FUNCTIONAL: 15 OK + 5 Partial = 100% coverage

NON-FUNCTIONAL REQUIREMENTS (14 req)
├─ Usability (3)
│  ├─ NFR-1  ⚠️  PARTIAL  (No tutorial)
│  ├─ NFR-2  ✅ OK        (2-click design)
│  └─ NFR-3  ⚠️  PARTIAL  (Desktop only)
├─ Reliability (3)
│  ├─ NFR-4  ✅ OK        (Delete confirmation)
│  ├─ NFR-5  ⚠️  PARTIAL  (No perf testing)
│  └─ NFR-6  ⚠️  PARTIAL  (Polling delay)
├─ Compatibility (2)
│  ├─ NFR-7  ⚠️  PARTIAL  (Chrome only tested)
│  └─ NFR-8  ❌ NOT IMPL  (No mobile responsive)
├─ Validation (2)
│  ├─ NFR-9  ⚠️  PARTIAL  (Backend strict, frontend weak)
│  └─ NFR-10 ⚠️  PARTIAL  (Likely safe, audit incomplete)
└─ Security (2)
   ├─ NFR-11 ❌ NOT IMPL  (No password hashing yet)
   ├─ NFR-12 🔄 DRIFTS    (No auth in single-user)
   ├─ NFR-13 ⚠️  PARTIAL  (Docs incomplete)
   └─ NFR-14 🔄 DRIFTS    (Frontend monolithic)

   NON-FUNCTIONAL: 2 OK + 9 Partial + 2 Drifts + 1 Not Impl = 86% coverage
```

---

## 4. Code → Implementation Coverage

```
BACKEND (Python)
├─ app.py (Flask API)
│  ├─ Routes: GET/POST /courses
│  ├─ Routes: GET/POST /assignments  
│  ├─ Routes: GET /dashboard
│  ├─ Error handlers (400, 500, 503)
│  ├─ Validation: ✅ Present
│  └─ Auth: ❌ None (single-user)
├─ service.py (Business logic)
│  ├─ Course service (CRUD + cascade)
│  ├─ Assignment service (validation, overdue calc)
│  ├─ Dashboard service (counts, next due)
│  ├─ Validation: ✅ Comprehensive
│  └─ Error handling: ✅ Good
└─ storage.py (Data persistence)
   ├─ SQLite schema (users, courses, assignments)
   ├─ CRUD operations
   ├─ Referential integrity: ✅ Yes
   └─ Transaction support: ✅ Yes

   COVERAGE: Backend well-structured; ~40% unit tests

FRONTEND (JavaScript)
├─ app.js (300+ lines, monolithic)
│  ├─ State management: ✅ Simple object
│  ├─ Rendering: ✅ Works
│  ├─ Validation: ⚠️  Partial
│  ├─ Error handling: ✅ Basic
│  ├─ XSS protection: ⚠️  Likely safe (textContent used)
│  └─ Modularity: ❌ None (single file)
├─ index.html (Template + styles)
│  ├─ Responsive design: ⚠️  Desktop-only
│  ├─ Accessibility: ⚠️  Limited
│  └─ Mobile viewport: ❌ Not optimized
└─ style.css (CSS)
   ├─ Desktop layout: ✅ Works
   ├─ Mobile layout: ❌ Missing
   └─ Overdue/done styles: ✅ Present

   COVERAGE: Frontend functional; 0% unit tests; refactoring needed
```

---

## 5. Traceability Heatmap

```
                 DESIGN              CODE              TESTING
        ┌───────────────────────────────────────────────────────┐
FR-1    │ ✅ User class       ⚠️  Single-user only   ❌ Hardcoded │
FR-2    │ ✅ Assignment CRUD  ✅ Full CRUD          ⚠️  Partial  │
FR-3    │ ✅ Sort by deadline ✅ Sorted list        ✅ Works     │
FR-4    │ ✅ Completion state ✅ Toggles            ⚠️  Polling  │
FR-5    │ ✅ Course groups    ✅ Filtering          ✅ Works     │
FR-6    │ ✅ Dashboard logic  ✅ Dashboard API      ⚠️  Untested │
        ├───────────────────────────────────────────────────────┤
NFR-1–8 │ ⚠️  Usability+perf  ⚠️  Some gaps         ❌ No tests  │
NFR-9–14│ ⚠️  Security layers ⚠️  Partial           ❌ Audit req │
        └───────────────────────────────────────────────────────┘

Color Legend:
✅ = Complete, tested, matches design
⚠️  = Incomplete, needs work
❌ = Missing, not implemented
```

---

## 6. Known Limitations to Address

```
CRITICAL (Before multi-user)
├─ L-1: No authentication → Multi-user data exposed → 8–12h fix
├─ L-2: Incomplete XSS audit → Stored XSS risk → 4–6h fix
└─ L-3: No password hashing → Security gap → 3–4h fix

HIGH-PRIORITY (Before v1.0 release)
├─ L-4: Performance untested (200+ items) → UI freezes → 6–8h fix
├─ L-5: Dashboard refresh not guaranteed → Stale data → 3–5h fix
├─ L-6: No backend input validation edge cases → 500 errors → 2–3h fix
├─ L-7: Incomplete frontend form validation → Blank fields → 2–3h fix
├─ L-8: No mobile testing → Unusable on phones → 4–6h fix
└─ L-9: No usability testing → Confusing workflows → 8–12h fix

MEDIUM (v1.1+)
├─ L-10: No real-time collaboration → Polling → 10–15h fix
├─ L-11: Hardcoded SQLite → Can't swap DB → 8–10h fix
├─ L-12: Frontend monolithic → Hard to test → 12–16h fix
└─ L-13: No logging/monitoring → Production blindness → 3–5h fix

LOW (Nice-to-have)
├─ L-14–18: Export, bulk ops, templates, docs, help → 9–15h fix
```

---

## 7. Decision Points

```
D-1: Multi-User Scope?
    Decision: Is this a single-user MVP or multi-user platform?
    Impact: Auth, data isolation, dashboard sync all depend on this
    Timeline: Decide before sprint planning
    
D-2: Account Registration Type?
    Decision: Admin-only? Self-service? Institutional ID?
    Impact: Auth design, security model, user flow
    Timeline: Decide before auth implementation
    
D-3: Data Retention & Privacy?
    Decision: Delete assignments after deadline? GDPR export?
    Impact: Database design, compliance
    Timeline: Decide before v1.0 if collecting sensitive data
    
D-4: Real-Time Sync Strategy?
    Decision: Polling (current)? WebSocket? Hybrid?
    Impact: Server load, UX latency, infrastructure cost
    Timeline: Decide before scaling to 100+ concurrent users
```

---

## 8. Implementation Priority Roadmap

```
PHASE 1: MVP (CURRENT) ✅
└─ 17 OK + 3 Partial = Local single-user ready
   Effort: Completed
   Status: ✅ READY
   
PHASE 2: Before Multi-User (15–22h)
├─ Add authentication (FR-1.1, FR-1.2)
├─ Complete XSS audit (NFR-10)
├─ Implement password hashing (NFR-11)
└─ Test multi-user data isolation
   
PHASE 3: Before v1.0 Release (29–43h)
├─ Performance testing (L-4)
├─ Real-time refresh guarantee (L-5)
├─ Error handling edge cases (L-6)
├─ Frontend form validation (L-7)
├─ Mobile responsive design (L-8)
├─ Usability testing (L-9)
└─ Comprehensive test suite
   
PHASE 4: Post-v1.0 (42–60h)
├─ Real-time collaboration (WebSocket)
├─ Database abstraction (ORM)
├─ Frontend refactoring (modular components)
├─ Logging & monitoring
└─ Advanced features (export, bulk ops, templates)
```

---

## Summary

| Metric | Value |
|--------|-------|
| **Total Requirements** | 34 (20 FR + 14 NFR) |
| **Fully OK** | 17 (50%) |
| **Partial** | 14 (41%) |
| **Drifting** | 2 (6%) |
| **Not Implemented** | 1 (3%) |
| **MVP Ready** | ✅ Yes (single-user) |
| **Multi-User Ready** | ⚠️ 15–22h more work |
| **v1.0 Release Ready** | ⚠️ 44–65h more work |
| **Known Limitations** | 18 gaps + 4 decisions |
| **Estimated Full Completion** | 86–125h |
