"""Punto de entrada: python run.py"""

from os import getenv

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=getenv("FLASK_DEBUG") == "1", port=int(getenv("PORT", "5001")))
