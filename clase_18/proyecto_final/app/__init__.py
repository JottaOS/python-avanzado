from flask import Flask

from app import errores
from app.config import Config
from app.database import db
from app.routes import auth, inicio, vinilos


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)
    if not app.config["SECRET_KEY"] or not app.config["SQLALCHEMY_DATABASE_URI"]:
        raise RuntimeError(
            "Faltan SECRET_KEY o DATABASE_URL. Copiá .env.example como .env."
        )

    db.init_app(app)

    # Todas las rutas exigen sesión iniciada, salvo las que auth.py declara públicas
    app.before_request(auth.exigir_login)
    for modulo in (auth, inicio, vinilos):
        app.register_blueprint(modulo.bp)

    errores.registrar(app)
    app.add_template_filter(formato_guaranies, "gs")
    return app


def formato_guaranies(valor: int) -> str:
    return f"{valor:,}".replace(",", ".")
