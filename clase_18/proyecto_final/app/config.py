import os
from pathlib import Path

from dotenv import load_dotenv

# Lee el archivo .env (junto a run.py) si existe
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    DATABASE_URL = os.getenv("DATABASE_URL")
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    # El navegador no envía la sesión en formularios POST de otros sitios
    SESSION_COOKIE_SAMESITE = "Lax"


if not Config.SECRET_KEY or not Config.DATABASE_URL:
    raise RuntimeError("Configure SECRET_KEY y DATABASE_URL en el archivo .env.")
