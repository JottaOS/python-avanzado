from flask import Flask

from app.config import Config
from app.database import db


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)
    if not app.config["SECRET_KEY"] or not app.config["SQLALCHEMY_DATABASE_URI"]:
        raise RuntimeError("Faltan SECRET_KEY o DATABASE_URL. Copiá .env.example como .env.")

    db.init_app(app)
    return app
