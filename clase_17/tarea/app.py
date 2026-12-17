from config import Config
from flask import Flask, abort, render_template

app = Flask(__name__)
app.config.from_object(Config)

# Datos de ejemplo
computadoras = [
    {
        "id": 1,
        "nombre": "PC Gamer Ryzen 7 RTX 4070",
        "cpu": "AMD Ryzen 7 7800X3D",
        "ram": "32 GB DDR5 6000 MHz",
        "almacenamiento": "SSD NVMe 1 TB",
        "placa_video": "NVIDIA GeForce RTX 4070 Super 12 GB",
        "placa_madre": "ASUS TUF Gaming B650-Plus",
        "precio": 12500000,
        "disponible": True,
        "imagen": "https://images.unsplash.com/photo-1587202372775-e229f172b9d7?w=600",
    },
    {
        "id": 2,
        "nombre": "PC Oficina Intel Core i3",
        "cpu": "Intel Core i3-12100",
        "ram": "8 GB DDR4 3200 MHz",
        "almacenamiento": "SSD 480 GB",
        "placa_video": "Intel UHD Graphics 730 (integrada)",
        "placa_madre": "Gigabyte H610M S2H",
        "precio": 3200000,
        "disponible": True,
        "imagen": "https://images.unsplash.com/photo-1587831990711-23ca6441447b?w=600",
    },
    {
        "id": 3,
        "nombre": "Workstation Ryzen 9 para Diseño",
        "cpu": "AMD Ryzen 9 7950X",
        "ram": "64 GB DDR5 5600 MHz",
        "almacenamiento": "SSD NVMe 2 TB + HDD 4 TB",
        "placa_video": "NVIDIA GeForce RTX 4080 Super 16 GB",
        "placa_madre": "MSI MAG X670E Tomahawk",
        "precio": 21800000,
        "disponible": False,
        "imagen": "https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?w=600",
    },
    {
        "id": 4,
        "nombre": "PC Gamer Intel Core i5 RTX 4060",
        "cpu": "Intel Core i5-13400F",
        "ram": "16 GB DDR4 3200 MHz",
        "almacenamiento": "SSD NVMe 1 TB",
        "placa_video": "NVIDIA GeForce RTX 4060 8 GB",
        "placa_madre": "ASRock B760M Pro RS",
        "precio": 7900000,
        "disponible": True,
        "imagen": "https://images.unsplash.com/photo-1593640408182-31c70c8268f5?w=600",
    },
    {
        "id": 5,
        "nombre": "PC Streaming Intel Core i7 RX 7800 XT",
        "cpu": "Intel Core i7-14700K",
        "ram": "32 GB DDR5 6000 MHz",
        "almacenamiento": "SSD NVMe 2 TB",
        "placa_video": "AMD Radeon RX 7800 XT 16 GB",
        "placa_madre": "ASUS ROG Strix Z790-A",
        "precio": 14300000,
        "disponible": False,
        "imagen": "https://images.unsplash.com/photo-1624705002806-5d72df19c3ad?w=600",
    },
]


@app.route("/")
def index():
    return render_template("index.html", computadoras=computadoras)


@app.route("/pc/<int:pc_id>")
def pc(pc_id):
    pc = next((c for c in computadoras if c["id"] == pc_id), None)
    if pc is None:
        abort(404)
    return render_template("detalle.html", pc=pc)


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
