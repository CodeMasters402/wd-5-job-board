# WD-5 · Job Board with Applicant Tracking (HireBoard)

Post a job, apply with a CV, and track every application from inbox to interview.

![HireBoard dashboard](assets/dashboard.png)

## Business problem
Small companies hiring through email and spreadsheets lose candidates between
"applied" and "interview". HireBoard gives them one board: public job listings,
CV applications, and a five-stage applicant pipeline (applied → screening →
interview → offer → rejected).

## Architecture
```
Next.js 15 frontend (port 3005)
        │  REST (JSON / multipart CV upload)
Django REST Framework API (port 8000)
        ├── JWT auth (SimpleJWT) — employers change application status
        ├── Swagger / OpenAPI docs (drf-spectacular) at /api/docs/
        └── PostgreSQL in production (env-configured), SQLite locally
```

## Tech stack
- **Frontend:** Next.js 15, React 19, TypeScript, Vitest
- **Backend:** Django 5.1, Django REST Framework, SimpleJWT, drf-spectacular, django-cors-headers
- **Database:** PostgreSQL (set `POSTGRES_*` env vars) / SQLite for local demo

## Key features
- Job CRUD with type, location, salary and skill chips; search + type filter
- Public apply flow with **CV file upload** (multipart), duplicate-email guard per job
- Applicant pipeline with status stages; status changes require a JWT
- Stats endpoint: open jobs, applications, counts per pipeline stage
- Seed command: 6 demo jobs, 4 demo applications across the pipeline
- Frontend works offline on seed data and switches to the live API when it is up

## Setup
```bash
# Backend
python3 -m venv .venv && .venv/bin/pip install -r backend/requirements.txt
cd backend && ../.venv/bin/python manage.py migrate && ../.venv/bin/python manage.py seed
../.venv/bin/python manage.py runserver 8000   # API + /api/docs/

# Frontend (separate terminal)
cd frontend && npm install && npm run dev      # http://localhost:3005
```

## Tests
- Backend: `cd backend && ../.venv/bin/python manage.py test` — **4/4 passed**
  (public list/stats, CV upload, JWT-gated status change, Swagger schema)
- Frontend: `cd frontend && npm test` — **3/3 passed** (search, type filter, pipeline counts)
- Production build passes; screenshot above is the real app on live seeded API data.

## What I would improve next
- Employer dashboard UI for moving candidates between stages (API already supports it)
- Email notifications on status change, resume parsing, job expiry dates
- Deploy: frontend on Vercel, API + PostgreSQL on Render/Railway
