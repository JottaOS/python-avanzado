from flask import Flask, render_template
from sqlalchemy.exc import OperationalError

from app.config import Config
from app.routes import artistas, auth, clientes, generos, index, ventas, vinilos

app = Flask(__name__)
app.config.from_object(Config)

# Todas las rutas exigen sesión iniciada, salvo las públicas de auth.py
app.before_request(auth.exigir_login)

for modulo in (auth, index, vinilos, artistas, generos, clientes, ventas):
    app.register_blueprint(modulo.bp)


@app.template_filter("gs")
def formato_guaranies(valor):
    return f"{int(valor):,}".replace(",", ".")


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


@app.errorhandler(405)
def metodo_no_permitido(error):
    mensaje = "La operación no está permitida para esta dirección."
    return render_template("error.html", mensaje=mensaje), 405


@app.errorhandler(OperationalError)
def base_no_disponible(error):
    app.logger.error("Error de base de datos", exc_info=error)
    mensaje = "No se pudo usar la base de datos. Verifique que ejecutó crear_tablas.py."
    return render_template("error.html", mensaje=mensaje), 503


@app.errorhandler(500)
def error_interno(error):
    return render_template("error.html", mensaje="Ocurrió un error inesperado."), 500
