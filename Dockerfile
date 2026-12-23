FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=10000

WORKDIR /app

RUN groupadd --system app && useradd --system --gid app --home-dir /app app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=app:app app/ ./app/
COPY --chown=app:app public/ ./public/
COPY --chown=app:app wsgi.py .
COPY --chown=app:app migrations/ ./migrations/



RUN mkdir -p /app/instance && chown app:app /app/instance

USER app

EXPOSE 10000

CMD ["sh", "-c", "DATABASE_URL=\"${DIRECT_DATABASE_URL:-$DATABASE_URL}\" python -m flask --app wsgi db upgrade && exec gunicorn --bind 0.0.0.0:${PORT:-10000} --workers 1 --access-logfile - --error-logfile - wsgi:app"]