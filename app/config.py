import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///merrywish.db")
    PUBLIC_BASE_URL = os.getenv("PUBLIC_BASE_URL", "http://localhost:5000").rstrip("/")
    MAX_CONTENT_LENGTH = 16 * 1024
    RATELIMIT_STORAGE_URI = "memory://"
