import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).with_name("variables.env"))

class Config:
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "clave-desarrollo"
    )

    APP_NAME = os.getenv(
        "APP_NAME",
        "Mi aplicación Flask"
    )

    DEBUG = os.getenv(
        "DEBUG", "False"
    ).lower() == "true"

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///app.db"
    )