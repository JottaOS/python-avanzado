"""Inicia la API con waitress (servidor WSGI para producción en Windows)."""
from waitress import serve

from app.main import app

if __name__ == "__main__":
    print("API escuchando en http://127.0.0.1:8000/api")
    serve(app, host="127.0.0.1", port=8000, threads=4)
