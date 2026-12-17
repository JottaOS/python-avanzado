from flask import Flask, flash, redirect, request, url_for

from app import api
from app.config import SECRET_KEY
from app.routes import clientes, index, productos, ventas

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Registrar blueprints bajo /tienda conservando el prefijo de cada sección
for modulo in (index, clientes, productos, ventas):
    app.register_blueprint(modulo.bp, url_prefix="/tienda" + (modulo.bp.url_prefix or ""))



@app.template_filter("gs")
def formato_guaranies(valor):
    return f"{int(valor):,}".replace(",", ".")


# Si la API falla en cualquier ruta, se avisa con un mensaje y se vuelve atrás
@app.errorhandler(api.ApiError)
def error_de_api(error):
    flash(str(error), "danger")
    destino = request.referrer
    if not destino or destino == request.url:
        destino = url_for("index.inicio")
    return redirect(destino)
