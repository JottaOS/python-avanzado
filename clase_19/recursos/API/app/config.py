import os
from pathlib import Path

from dotenv import load_dotenv

# Lee el archivo .env (junto a serve.py) si existe
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

# XAMPP: usuario root sin contraseña por defecto
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:@localhost:3306/tienda_clase19?charset=utf8mb4",
)
