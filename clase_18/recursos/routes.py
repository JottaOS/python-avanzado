from flask_sqlalchemy import SQLAlchemy
from flask import Blueprint, render_template, request, redirect, url_for
from decimal import Decimal
from models import db, User, Producto
from werkzeug.security import generate_password_hash, check_password_hash

routes = Blueprint("routes", __name__)

@routes.route("/")
def home():
    return redirect(url_for("routes.login"))

@routes.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            return redirect(url_for("routes.index"))
        else:
            return render_template("login.html", error="Nombre de usuario o contraseña incorrectos")
    return render_template("login.html")

@routes.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        hashed_password = generate_password_hash(password)
        user = User(username=username, password=hashed_password)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for("routes.login"))
    return render_template("register.html")

@routes.route("/index")
def index():
    productos = Producto.query.all()
    return render_template("index.html", productos=productos)

@routes.route("/logout")
def logout():
    return redirect(url_for("routes.login"))

def validar_producto():
    campos = {
        "nombre": "Nombre",
        "descripcion": "Descripción",
        "precio": "Precio",
        "cantidad": "Cantidad",
    }
    datos = {campo: request.form.get(campo, "") for campo in campos}
    faltantes = [etiqueta for campo, etiqueta in campos.items() if not datos[campo].strip()]
    if faltantes:
        return None, "Los siguientes campos son obligatorios: " + ", ".join(faltantes)
    try:
        precio = Decimal(datos["precio"])
        cantidad = int(datos["cantidad"])
    except ValueError:
        return None, "El precio debe ser un número y la cantidad un número entero."
    return (datos["nombre"], datos["descripcion"], precio, cantidad), None

@routes.route("/producto/nuevo", methods=["GET", "POST"])
def nuevo_producto():
    if request.method == "POST":
        datos, error = validar_producto()
        if datos is None:
            return render_template("nuevo.html", error=error), 400
        nombre, descripcion, precio, cantidad = datos
        producto = Producto(nombre=nombre, descripcion=descripcion, precio=precio, cantidad=cantidad)
        db.session.add(producto)
        db.session.commit()
        return redirect(url_for("routes.listar_productos"))
    return render_template("nuevo.html")

@routes.route("/producto/<int:id>/editar", methods=["GET", "POST"])
def editar_producto(id):
    producto = Producto.query.get_or_404(id)
    if request.method == "POST":
        datos, error = validar_producto()
        if datos is None:
            return render_template("editar.html", producto=producto, error=error), 400
        producto.nombre, producto.descripcion, producto.precio, producto.cantidad = datos
        db.session.commit()
        return redirect(url_for("routes.listar_productos"))
    return render_template("editar.html", producto=producto)

@routes.route("/producto/<int:id>/eliminar", methods=["POST"])
def eliminar_producto(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return redirect(url_for("routes.listar_productos"))

@routes.route("/producto", methods=["GET"])
def listar_productos():
    productos = Producto.query.all()
    return render_template("productos.html", productos=productos)
