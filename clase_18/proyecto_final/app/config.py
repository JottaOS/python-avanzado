from os import getenv
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")


class Config:
    SECRET_KEY = getenv("SECRET_KEY")
    SQLALCHEMY_DATABASE_URI = getenv("DATABASE_URL")
    # El navegador no envía la sesión en formularios POST de otros sitios (CSRF)
    SESSION_COOKIE_SAMESITE = "Lax"
