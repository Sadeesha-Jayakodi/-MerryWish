# MerryWish
Create and share personalised Christmas cards. Flask, SQLAlchemy, plain JavaScript.

## Run locally
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements-dev.txt
    cp .env.example .env             # Windows: copy .env.example .env
    flask --app wsgi run --debug

Open http://localhost:5000

## Test
    python -m pytest

## Not done yet
Migrations, Docker, GitHub Actions, deployment (PostgreSQL), screenshots.
