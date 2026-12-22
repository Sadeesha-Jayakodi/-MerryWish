import os

def get_database_url():
    url=os.getenv("DATABASE_URL", "sqlite:///merrywish.db")
    if url.startswith("postgres://"):
        url=url.replace("postgres://","postgresql+psycopg://",1)
    elif url.startswith("postgressql://"):
        url=url.replace("postgresql://","postgresql+psycopg://",1)
    return url

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only")
    SQLALCHEMY_DATABASE_URI = get_database_url()
    PUBLIC_BASE_URL = os.getenv("PUBLIC_BASE_URL", "http://localhost:5000").rstrip("/")
    MAX_CONTENT_LENGTH = 16 * 1024
    RATELIMIT_STORAGE_URI = "memory://"
