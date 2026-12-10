# TaskTrack Traceability — Interactive Diagrams (Mermaid)

## Requirement → Design → Code → Evidence Flow

```mermaid
graph LR
    REQ["Requirements<br/>(20 FR + 14 NFR)"]
    DESIGN["Design<br/>(User, Course,<br/>Assignment classes)"]
    CODE["Code<br/>(Backend Python<br/>+ Frontend JS)"]
    TEST["Testing<br/>(40% backend,<br/>0% frontend)"]
    
    REQ -->|map| DESIGN
    DESIGN -->|implement| CODE
    CODE -->|verify| TEST
    
    style REQ fill:#e1f5ff
    style DESIGN fill:#f3e5f5
    style CODE fill:#e8f5e9
    style TEST fill:#fce4ec
```

## Status Overview

```mermaid
pie title TaskTrack Requirement Completion Status
    "OK (17)" : 50
    "Partial (14)" : 41
    "Drifting (2)" : 6
    "Not Impl (1)" : 3
```

## Functional Requirements Status

```mermaid
graph TD
    FR["FUNCTIONAL<br/>20 Requirements"]
    
    FR-1["FR-1: Account Access<br/>⚠️ 2 Partial<br/>(Auth skipped, single-user)"]
    FR-2["FR-2: Assignment Mgmt<br/>✅ 6 OK | ⚠️ 1 Partial<br/>(All CRUD ops work)"]
    FR-3["FR-3: Upcoming View<br/>✅ 4 OK<br/>(Sorted by deadline)"]
    FR-4["FR-4: Completion Status<br/>✅ 3 OK | ⚠️ 1 Partial<br/>(Polling delays)"]
    FR-5["FR-5: Course Organization<br/>✅ 4 OK<br/>(Full filtering)"]
    FR-6["FR-6: Dashboard<br/>✅ 4 OK<br/>(Stats & next due)"]
    
    FR --> FR-1
    FR --> FR-2
    FR --> FR-3
    FR --> FR-4
    FR --> FR-5
    FR --> FR-6
    
    style FR fill:#c8e6c9
    style FR-1 fill:#fff9c4
    style FR-2 fill:#c8e6c9
    style FR-3 fill:#c8e6c9
    style FR-4 fill:#fff9c4
    style FR-5 fill:#c8e6c9
    style FR-6 fill:#c8e6c9
```

## Non-Functional Requirements Status

```mermaid
graph TD
    NFR["NON-FUNCTIONAL<br/>14 Requirements"]
    
    NFR-U["Usability (3)<br/>✅ 1 OK | ⚠️ 2 Partial<br/>(No tutorial, desktop only)"]
    NFR-R["Reliability (3)<br/>✅ 1 OK | ⚠️ 2 Partial<br/>(Perf untested, polling)"]
    NFR-C["Compatibility (2)<br/>⚠️ 1 Partial | ❌ 1 Not Impl<br/>(Chrome only, no mobile)"]
    NFR-V["Validation (2)<br/>⚠️ 2 Partial<br/>(Backend strict, frontend weak)"]
    NFR-S["Security (4)<br/>✅ 0 OK | ⚠️ 2 Partial | 🔄 2 Drift<br/>(No auth, XSS audit incomplete)"]
    
    NFR --> NFR-U
    NFR --> NFR-R
    NFR --> NFR-C
    NFR --> NFR-V
    NFR --> NFR-S
    
    style NFR fill:#ffcccc
    style NFR-U fill:#fff9c4
    style NFR-R fill:#fff9c4
    style NFR-C fill:#ffcccc
    style NFR-V fill:#fff9c4
    style NFR-S fill:#ff9999
```

## Code Architecture & Coverage

```mermaid
graph TD
    APP["TaskTrack Application"]
    
    BACKEND["Backend (Python)"]
    API["Flask API<br/>app.py<br/>✅ Routes: OK<br/>✅ Validation: OK<br/>❌ Auth: None"]
    SERVICE["Service Layer<br/>service.py<br/>✅ CRUD: OK<br/>✅ Overdue calc: OK<br/>✅ Dashboard: OK"]
    STORAGE["Storage Layer<br/>storage.py<br/>✅ SQLite: OK<br/>✅ Referential integrity: OK<br/>⚠️ No DB abstraction"]
    TEST1["Testing<br/>test_backend.py<br/>⚠️ ~40% coverage"]
    
    FRONTEND["Frontend (JavaScript)"]
    APP_JS["app.js (300+ lines)<br/>⚠️ Monolithic<br/>✅ Renders: OK<br/>⚠️ Validation: Partial<br/>⚠️ XSS: Likely safe"]
    HTML["index.html<br/>✅ Works on desktop<br/>❌ Not mobile responsive"]
    CSS["style.css<br/>✅ Overdue/done styles: OK<br/>❌ No mobile queries"]
    TEST2["Testing<br/>❌ 0% coverage"]
    
    APP --> BACKEND
    APP --> FRONTEND
    
    BACKEND --> API
    BACKEND --> SERVICE
    BACKEND --> STORAGE
    BACKEND --> TEST1
    
    FRONTEND --> APP_JS
    FRONTEND --> HTML
    FRONTEND --> CSS
    FRONTEND --> TEST2
    
    style APP fill:#f0f0f0
    style BACKEND fill:#e8f5e9
    style FRONTEND fill:#fff3e0
    style TEST1 fill:#fff9c4
    style TEST2 fill:#ffcccc
```

## Requirement Traceability Chain (Example: FR-2.1)

```mermaid
graph LR
    REQ["FR-2.1:<br/>Create assignment<br/>with title,<br/>course, date"]
    
    DESIGN["Design:<br/>Assignment class<br/>+ validation<br/>in service"]
    
    BACKEND["Backend Code:<br/>app.py L73-85<br/>POST /assignments"]
    
    SERVICE["Service Layer:<br/>service.py L60-70<br/>validate & save"]
    
    STORAGE["Storage:<br/>storage.py<br/>SQLite insert"]
    
    FRONTEND["Frontend:<br/>app.js L200-220<br/>Form submit"]
    
    STATUS["Status:<br/>✅ OK<br/>(Fully traced<br/>& tested)"]
    
    REQ -->|map| DESIGN
    DESIGN -->|implement| BACKEND
    BACKEND -->|validate| SERVICE
    SERVICE -->|persist| STORAGE
    DESIGN -->|UI| FRONTEND
    FRONTEND & BACKEND -->|evidence| STATUS
    
    style REQ fill:#e1f5ff
    style DESIGN fill:#f3e5f5
    style BACKEND fill:#e8f5e9
    style SERVICE fill:#e8f5e9
    style STORAGE fill:#e8f5e9
    style FRONTEND fill:#fff3e0
    style STATUS fill:#c8e6c9
```

## MVP Deployment Readiness

```mermaid
graph LR
    MVP["Single-User<br/>MVP"]
    MULTI["Multi-User<br/>Ready"]
    V1["v1.0 Release<br/>Ready"]
    PROD["Production<br/>Grade"]
    
    MVP -->|+15-22h<br/>L-1,2,3| MULTI
    MULTI -->|+29-43h<br/>L-4 to L-9| V1
    V1 -->|+42-60h<br/>L-10 to L-18| PROD
    
    MVP -->|Status| STATUS1["✅ Ready now"]
    MULTI -->|Status| STATUS2["⚠️ 1-2 weeks"]
    V1 -->|Status| STATUS3["⚠️ 2-3 weeks"]
    PROD -->|Status| STATUS4["⚠️ 3-4 weeks"]
    
    style MVP fill:#c8e6c9
    style MULTI fill:#fff9c4
    style V1 fill:#fff9c4
    style PROD fill:#ffcccc
    style STATUS1 fill:#c8e6c9
    style STATUS2 fill:#fff9c4
    style STATUS3 fill:#fff9c4
    style STATUS4 fill:#ffcccc
```

## Critical Path: Most Important Work

```mermaid
graph TD
    START["Current State<br/>58% OK"]
    
    AUTH["L-1: Add Authentication<br/>8-12h<br/>Blocks: Multi-user"]
    XSS["L-2: XSS Audit & Fix<br/>4-6h<br/>Blocks: Security"]
    PASS["L-3: Password Hashing<br/>3-4h<br/>Blocks: Secure auth"]
    
    PERF["L-4: Performance Testing<br/>6-8h<br/>Blocks: v1.0"]
    DASH["L-5: Real-time Refresh<br/>3-5h<br/>Blocks: v1.0"]
    VAL["L-6-7: Validation Complete<br/>4-6h<br/>Blocks: v1.0"]
    MOBILE["L-8: Mobile Responsive<br/>4-6h<br/>Blocks: v1.0"]
    UX["L-9: Usability Testing<br/>8-12h<br/>Blocks: v1.0"]
    
    PHASE2["Multi-User<br/>Deployment Ready<br/>15-22h total"]
    PHASE3["v1.0 Release<br/>Ready<br/>29-43h total"]
    
    START --> AUTH
    AUTH --> PASS
    PASS --> XSS
    
    AUTH --> PHASE2
    XSS --> PHASE2
    PASS --> PHASE2
    
    PHASE2 --> PERF
    PERF --> DASH
    DASH --> VAL
    VAL --> MOBILE
    MOBILE --> UX
    UX --> PHASE3
    
    style START fill:#c8e6c9
    style AUTH fill:#ff9999
    style XSS fill:#ff9999
    style PASS fill:#ff9999
    style PERF fill:#fff9c4
    style DASH fill:#fff9c4
    style VAL fill:#fff9c4
    style MOBILE fill:#fff9c4
    style UX fill:#fff9c4
    style PHASE2 fill:#fff9c4
    style PHASE3 fill:#fff9c4
```

## Decision Points Tree

```mermaid
graph TD
    START["Major Decisions<br/>Required"]
    
    D1["D-1: Multi-User Scope?<br/>Single-user MVP or<br/>platform?"]
    D1A["→ MVP"]
    D1B["→ Platform"]
    
    D2["D-2: Account Registration?<br/>Admin / Self-service /<br/>Institutional ID?"]
    
    D3["D-3: Data Retention?<br/>Delete after deadline?<br/>GDPR export?"]
    
    D4["D-4: Real-Time Sync?<br/>Polling / WebSocket /<br/>Hybrid?"]
    
    START --> D1
    START --> D2
    START --> D3
    START --> D4
    
    D1 --> D1A
    D1 --> D1B
    
    style START fill:#ff9999
    style D1 fill:#ffcccc
    style D2 fill:#ffcccc
    style D3 fill:#ffcccc
    style D4 fill:#ffcccc
    style D1A fill:#fff9c4
    style D1B fill:#fff9c4
```
