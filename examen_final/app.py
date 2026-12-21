from config import SECRET_KEY
from flask import Flask, redirect, render_template, url_for
from routes import asignaciones, auth, laboratorios
from sqlalchemy.exc import OperationalError

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Todas las rutas exigen sesión iniciada, salvo las públicas de auth.py
app.before_request(auth.exigir_login)

RUTAS = [
    ("/login", auth.login, ["GET", "POST"]),
    ("/crear_cuenta", auth.crear_cuenta, ["GET", "POST"]),
    ("/logout", auth.logout, ["GET"]),
    # asignacinoes
    ("/asignaciones", asignaciones.lista_asignaciones, ["GET"]),
    ("/asignaciones/nueva", asignaciones.nueva_asignacion, ["POST"]),
    ("/asignaciones/<int:id>", asignaciones.detalle_asignacion, ["GET"]),
    ("/asignaciones/<int:id>/cancelar", asignaciones.cancelar_asignacion, ["POST"]),
    # laboratorios
    ("/api/laboratorios", laboratorios.listar_laboratorios, ["GET"]),
    ("/api/laboratorios", laboratorios.crear_laboratorio, ["POST"]),
    ("/api/laboratorios/<int:id>", laboratorios.obtener_laboratorio, ["GET"]),
    ("/api/laboratorios/<int:id>", laboratorios.editar_laboratorio, ["PUT"]),
    ("/api/laboratorios/<int:id>", laboratorios.eliminar_laboratorio, ["DELETE"]),
]


for url, vista, metodos in RUTAS:
    app.add_url_rule(url, view_func=vista, methods=metodos)


@app.get("/")
def inicio():
    return redirect(url_for("lista_asignaciones"))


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


if __name__ == "__main__":
    app.run(debug=True)
