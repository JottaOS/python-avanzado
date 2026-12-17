"""Inicia el cliente web con waitress."""
from waitress import serve

from app.main import app

if __name__ == "__main__":
    print("Cliente web escuchando en http://127.0.0.1:8001/tienda/")
    serve(app, host="127.0.0.1", port=8001, threads=4)

