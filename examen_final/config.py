import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

SECRET_KEY = os.getenv("SECRET_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")

print("SECRET DB")
print(SECRET_KEY)
print(DATABASE_URL)

if not SECRET_KEY or not DATABASE_URL:
    raise RuntimeError("Configurar SECRET_KEY o DATABASE_URL en .env")
