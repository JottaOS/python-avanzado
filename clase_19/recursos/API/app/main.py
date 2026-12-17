from flask import Flask, jsonify
from sqlalchemy.exc import IntegrityError, OperationalError

from app.routes import clientes, productos, ventas

app = Flask(__name__)
app.json.ensure_ascii = False

for modulo in (clientes, productos, ventas):
    app.register_blueprint(modulo.bp)


@app.get("/api")
def estado():
    return jsonify({"api": "Tienda Clase 19", "estado": "ok"})


# Cada excepción de los servicios se traduce a un código HTTP
@app.errorhandler(ValueError)
@app.errorhandler(KeyError)
@app.errorhandler(TypeError)
def datos_invalidos(error):
    return jsonify({"error": str(error)}), 400


@app.errorhandler(LookupError)
def no_encontrado(error):
    return jsonify({"error": str(error.args[0])}), 404


@app.errorhandler(IntegrityError)
def conflicto(error):
    return jsonify({"error": "No se puede eliminar: tiene registros relacionados."}), 409


@app.errorhandler(OperationalError)
def base_no_disponible(error):
    return jsonify({"error": "No se pudo conectar con la base de datos."}), 503
