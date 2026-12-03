# Django AI Resume Screener

A Django REST Framework backend starter for managing resumes, job descriptions, and AI-assisted candidate matching.

## Features
- JWT authentication
- Resume upload and metadata API
- Job description CRUD
- Candidate/job match records with score and explanation fields
- Service boundary for plugging in an LLM or local NLP model
- PostgreSQL-ready configuration (SQLite by default)

> AI parsing and scoring are integration points, not a production model. The current service returns a transparent baseline until a model provider is configured.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API base: `/api/`
- `/api/token/`, `/api/token/refresh/`
- `/api/resumes/`
- `/api/jobs/`
- `/api/matches/`

## Configuration
Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`, and optionally `DATABASE_URL` in your environment. Do not commit real secrets or candidate personal data.

## Roadmap
- Add secure PDF/DOCX text extraction
- Integrate embeddings and semantic retrieval
- Add configurable LLM-based matching with evaluation datasets
- Add background processing, retention policies, and audit logs
- Expand automated tests and deployment configuration

## Status
Starter implementation. Run tests and perform a security/privacy review before production use.
