# Knowledge Base API

Django project foundation for the Week 2 Knowledge Base assignment. It maps the
Week 1 PostgreSQL schema to Django models and provides Django Admin and a simple
health check endpoint.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. If you do not already have a `.env`, copy `.env.example` to `.env`; then set
   `DJANGO_SECRET_KEY` and your local PostgreSQL connection values. Do not
   commit `.env`.
4. Create the PostgreSQL database named in `DB_NAME`.
5. Run `python manage.py migrate` for a new database. If you already created the
   Week 1 tables from `schema.sql`, use `python manage.py migrate --fake-initial`
   to record the matching initial migration.
6. Create an admin login with `python manage.py createsuperuser`.
7. Start the server with `python manage.py runserver`.

## Sample data

After applying migrations, populate the database with repeatable sample data:

```sh
python manage.py seed_documents
```

The command creates or refreshes 1,000 sample documents across five categories,
12 tags, available authors (adding sample authors as needed to reach five), and
four publication statuses. Use `python manage.py seed_documents --count 2000`
to create or refresh a different number of sample documents.

The admin is available at `/admin/`, and `/health/` returns a basic status
response. The `User` model represents the Week 1 `users` table; password hashes
are excluded from the Django Admin form, and user records cannot be added there.
