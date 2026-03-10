# SARC Web CTM Assignment 2026-27: Centralized SSO + PMP Integration

This repository implements the full Web CTM assignment stack for SARC IIT Bombay:
- `centralised_backend/` — Centralized Django authentication backend (JWT issuer, password store)
- `pmp_website/backend/` — Django backend for mentorship portal + resume verification workflow
- `pmp_website/frontend/` — React app consuming both backends
- `pmp_website/database/` — PMP database init scripts
- `centralised_backend/database/` — Auth database init scripts
- `docker-compose.yml` — All 5 services with two independent PostgreSQL databases
- `.github/workflows/ci.yml` — GitHub Actions CI/CD pipeline

---

## Architecture

```
Browser (localhost:3000)
    │
    ├──► Auth Service (localhost:8000)  ←── auth_db (PostgreSQL, port 5433)
    │         Issues JWTs, stores hashed passwords ONLY
    │
    └──► PMP Service (localhost:8001)   ←── pmp_db  (PostgreSQL, port 5434)
              Verifies JWTs via auth service call, never stores passwords
```

### Core Rules Enforced
- Passwords stored **only** in auth DB — hashed with PBKDF2, never in plain text
- PMP backend **never** stores passwords, **never** authenticates credentials directly
- PMP backend **never** issues JWTs — only the auth service does
- Every PMP request verifies the JWT by calling `auth-service:8000/api/auth/verify-token/`
- The two PostgreSQL databases are fully independent with no shared tables

---

## Quick Start (Docker — Recommended)

```bash
git clone <your-repo-url>
cd sarc-sso
docker compose up --build
```

This starts all 5 services automatically. No manual setup needed.

### URLs After Starting
| Service | URL |
|---|---|
| React Frontend | http://localhost:3000 |
| Auth Admin | http://localhost:8000/admin |
| PMP Admin | http://localhost:8001/admin |
| Login API | http://localhost:8000/api/auth/login/ |
| Register API | http://localhost:8000/api/auth/register/ |
| Verify Token API | http://localhost:8000/api/auth/verify-token/ |
| PMP Profile API | http://localhost:8001/api/pmp/me/ |
| Resume Upload API | http://localhost:8001/api/resume/upload/ |

### Create Admin Users (optional, for admin panel access)
```bash
docker compose exec auth_service python manage.py createsuperuser
docker compose exec pmp_service python manage.py createsuperuser
```

---

## Local Development Setup (Without Docker)

> **Note:** Use `python3` on Ubuntu/WSL/Mac. Use `python` on Windows if Python 3 is your default.

### Prerequisites
- Python 3.10+
- Node.js 18+
- pip

### Install Python dependencies
```bash
# From the root sarc-sso/ directory
pip3 install -r requirements.txt
```

### Terminal 1 — Auth Service
```bash
# From sarc-sso/ root directory
cd centralised_backend
python3 manage.py migrate
python3 manage.py runserver 8000
```

### Terminal 2 — PMP Service
```bash
# From sarc-sso/ root directory (new terminal)
cd pmp_website/backend
python3 manage.py migrate
python3 manage.py runserver 8001
```

### Terminal 3 — Frontend
```bash
# From sarc-sso/ root directory (new terminal)
cd pmp_website/frontend
npm install
npm run dev
```

> Frontend runs on http://localhost:5173 in dev mode.

---

## Auth API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register new user (stores hashed password) |
| POST | `/api/auth/login/` | Login — returns JWT access + refresh tokens |
| POST | `/api/auth/refresh/` | Get new access token using refresh token |
| POST | `/api/auth/verify-token/` | Validate JWT and return identity (used by PMP internally) |

---

## PMP API Endpoints

All PMP endpoints require `Authorization: Bearer <token>` header.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/pmp/register/` | Relay registration to auth service + create local profile |
| GET | `/api/pmp/me/` | Get current user's PMP profile |
| GET/POST | `/api/pmp/mentors/` | List / save mentors |
| GET/POST | `/api/pmp/sessions/` | List / add mentorship sessions |
| GET/POST | `/api/pmp/wishlist/` | List / add wishlist items |

---

## Resume Verification API

Resume endpoints use role-based headers instead of JWT:

| Header | Values |
|---|---|
| `X-User-Role` | `student` / `reviewer` / `admin` |
| `X-User-Roll-Number` | Acting user's roll number |

| Method | Endpoint | Description | Allowed Roles |
|---|---|---|---|
| POST | `/api/resume/upload/` | Upload resume URL, creates versioned entry | student, admin |
| GET | `/api/resume/versions/?roll_number=` | List all resume versions for a student | student, reviewer, admin |
| POST | `/api/resume/feedback/` | Submit feedback on a specific version | reviewer, admin |
| GET | `/api/resume/feedback-history/?roll_number=` | View all feedback for a student | student, reviewer, admin |

---

## User Registration Flow

```
1. User fills form at http://localhost:3000/register
2. Frontend  →  POST /api/pmp/register/  →  PMP backend
3. PMP       →  POST /api/auth/register/ →  Auth service
4. Auth service hashes password, stores user in auth_db
5. PMP stores profile (no password) in pmp_db
6. User logs in  →  POST /api/auth/login/  →  JWT issued by auth service
7. Frontend stores JWT in sessionStorage
8. Every PMP request sends: Authorization: Bearer <token>
9. PMP calls /api/auth/verify-token/ to validate on each request
```

---

## Database Schema

### Auth DB (`auth_db`) — port 5433
| Table | Key Fields |
|---|---|
| `accounts_member` | username, name, roll_number, hostel_number, **password (hashed)**, created_at |

### PMP DB (`pmp_db`) — port 5434
| Table | Description |
|---|---|
| `PMPProfile` | Roll-number keyed local profile — **no password field** |
| `SavedMentor` | Saved mentor cards per user |
| `MentorshipSession` | Session records with status tracking |
| `WishlistItem` | Company/role wishlist with priority |
| `ResumeSubmission` | Student-level resume submission record |
| `ResumeVersion` | Versioned resume URL history |
| `ReviewAssignment` | Reviewer mapped to a submission |
| `ResumeFeedback` | Feedback linked to reviewer and specific version |

---

## Running Tests

```bash
# With Docker (recommended)
docker compose exec auth_service python manage.py test
docker compose exec pmp_service python manage.py test

# Without Docker
cd centralised_backend && python3 manage.py test
cd pmp_website/backend && python3 manage.py test
```

---

## CI/CD Pipeline

GitHub Actions: `.github/workflows/ci.yml`

Triggers on every push and pull request to `main`:
- **Backend (auth_service)**: migrate → test → check
- **Backend (PMP)**: migrate → test → check  
- **Frontend**: npm install → build

---

## Assignment Demo Checklist

1. Run `docker compose up --build` — all 5 containers start ✅
2. Register at http://localhost:3000 — form relays through PMP to auth service ✅
3. Login — JWT issued **only** by auth service (port 8000) ✅
4. F12 → Network → click any PMP request → Headers → see `Authorization: Bearer ...` ✅
5. http://localhost:8000/admin → Members table → password is hashed, stored only here ✅
6. http://localhost:8001/admin → PMP Profiles → **no password field at all** ✅
7. Resume Portal → upload twice → Version 1 and Version 2 listed ✅
8. Direct browser visit to http://localhost:8001/api/pmp/me/ → `403 Missing bearer token` ✅
9. CI pipeline passes green on GitHub Actions ✅
