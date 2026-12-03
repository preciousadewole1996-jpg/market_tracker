# Market Tracker

## Project Purpose
Brief overview of what Market Tracker does and the problem it solves.

## Target Audience
Who this application is built for (e.g., small business owners, inventory managers, market vendors).

## UX, Design & Diagrams
- User stories and core workflows
- Wireframes / layout decisions (link or embed images/diagrams from `docs/`)

## Database Schema
Overview of your Django models (e.g., `inventory` models, fields, and relationships).

## Testing Summary
- Manual test cases performed (CRUD operations, authentication, responsiveness)
- Automated tests run via `python manage.py test`

## External Code Attribution
Credit any third-party libraries, CSS frameworks, icons, or tutorials referenced.

## Deployment Steps (Heroku)
1. Clone the repository and create a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Configure environment variables (`SECRET_KEY`, `DATABASE_URL`, `ALLOWED_HOSTS`).
4. Create a Heroku app and push the repository; Heroku uses `Procfile` to run `gunicorn` and `migrate`.