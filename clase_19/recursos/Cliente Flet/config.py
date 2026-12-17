import json
import os
import sys
from pathlib import Path

# Junto al .exe (o a main.py) se puede colocar un config.json: {"API_URL": "http://localhost/api"}
carpeta = Path(sys.executable).parent if getattr(sys, "frozen", False) else Path(__file__).parent
archivo = carpeta / "config.json"

API_URL = os.getenv("API_URL", "http://localhost/api")
if archivo.is_file():
    API_URL = json.loads(archivo.read_text(encoding="utf-8")).get("API_URL", API_URL)
