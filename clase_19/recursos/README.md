# Clase 19 – Sistema de ventas: API + dos clientes

Misma tienda de la clase 11 (ventas, productos y clientes), pero separada en capas que se comunican por HTTP:

```
Navegador (tu PC)
     ↓
http://localhost/tienda/  ← Apache actúa como "proxy inverso"
     ↓
http://127.0.0.1:8001 (Cliente Web - Flask + waitress)
     ↓
http://localhost/api (peticiones HTTP a la API)
     ↓
http://127.0.0.1:8000 (API - Flask + SQLAlchemy + waitress)
     ↓
MySQL (XAMPP)
```

Otra forma de conectarse (sin Apache):
```
http://127.0.0.1:8001/tienda  → Cliente Web (directo)
http://127.0.0.1:8000/api     → API (directo)
```

Estructura de carpetas:
Clase 19/
├── API/                    Lógica y base de datos (única que toca MySQL)
│   ├── app/models/         Modelos SQLAlchemy 2.x con Mapped
│   ├── app/services/       Reglas de negocio (stock, IVA, validaciones)
│   ├── app/routes/         Endpoints JSON (Blueprints)
│   ├── app/main.py         App Flask + manejo de errores -> códigos HTTP
│   ├── crear_tablas.py     Crea la BD, tablas y datos de ejemplo
│   └── serve.py            Arranca waitress (puerto 8000)
├── Cliente Web/            Flask + render_template (puerto 8001, publicado en /tienda)
│   └── app/{routes,templates,api.py}
├── Cliente Flet/           App de escritorio -> .exe con icono + instalador
├── apache/tienda.conf      Proxy inverso para XAMPP
└── iniciar_servidores.bat
```

## 1. Preparar el entorno
```
pip install -r API/requirements.txt -r "Cliente Web/requirements.txt" -r "Cliente Flet/requirements.txt"
```
Iniciar **MySQL** desde el panel de XAMPP y luego:
```
cd API
python crear_tablas.py
```
Usa `mysql+pymysql://root:@localhost:3306/tienda_clase19`. Para otra conexión, copiar `.env.example` a `.env`.

## 2. Publicar con Apache (XAMPP)

### Configuración de Apache (una sola vez)
1. Abre `C:\xampp\apache\conf\httpd.conf` y descomenta estas líneas (elimina el `#`):
   ```
   LoadModule proxy_module modules/mod_proxy.so
   LoadModule proxy_http_module modules/mod_proxy_http.so
   ```
2. Abre `C:\xampp\apache\conf\extra\httpd-vhosts.conf` y agrega al final:
   ```
   # Tienda Clase 19 - Proxy Inverso (API y Cliente Web)
   ProxyPreserveHost On
   
   # API REST  ->  http://localhost/api
   ProxyPass        /api    http://127.0.0.1:8000/api
   ProxyPassReverse /api    http://127.0.0.1:8000/api
   
   # Cliente web  ->  http://localhost/tienda/
   ProxyPass        /tienda http://127.0.0.1:8001/tienda
   ProxyPassReverse /tienda http://127.0.0.1:8001/tienda
   ```
3. Reinicia Apache desde el panel de XAMPP (o ejecuta: `C:\xampp\apache\bin\apache_restart.bat`).

### Iniciar los servidores
1. Desde el panel de XAMPP: **Start → MySQL** (para la base de datos).
2. Desde el panel de XAMPP: **Start → Apache** (proxy inverso).
3. Ejecuta `iniciar_servidores.bat` (inicia la API y el cliente web con waitress).
4. Espera ~2 segundos y abre en tu navegador:
   - **http://localhost/tienda/** → Cliente Web (Flask)
   - **http://localhost/api/productos** → API (JSON)

**Notas:**
- El cliente web está en `http://127.0.0.1:8001/tienda` (directo) o `http://localhost/tienda/` (vía Apache).
- La API está en `http://127.0.0.1:8000/api` (directo) o `http://localhost/api` (vía Apache).
- El lanzador configura el cliente web para usar `http://localhost/api`; al iniciarlo manualmente, usa `http://127.0.0.1:8000/api` por defecto (ver `app/config.py`).

## 3. Cliente Flet (.exe)
```
cd "Cliente Flet"
python main.py          # prueba en desarrollo (API_URL por defecto: http://localhost/api)
build.bat               # genera dist\TiendaClase19.exe con icono (assets\icono.ico)
```
Para un instalador, abrir `instalador.iss` con [Inno Setup](https://jrsoftware.org/isdl.php) y compilar: genera `instalador\Instalar-TiendaClase19.exe`.
La URL de la API se cambia en el `config.json` que queda junto al .exe (ver `config.ejemplo.json`).
Para otro icono, reemplazar `assets/icono.ico`.

## Endpoints de la API
| Recurso | Métodos |
|---|---|
| `/api/clientes`, `/api/productos` | `GET ?q=` · `POST` · `GET/PUT/DELETE /<id>` |
| `/api/ventas` | `GET ?documento=&fecha=` · `POST {id_cliente, lineas:[{id_producto,cantidad}]}` · `GET /<id>` |

Errores: JSON `{"error": "..."}` con 400 (datos inválidos), 404, 409 (registros relacionados) o 503 (sin BD).

## Puntos para explicar
- Solo la API usa SQLAlchemy; los clientes no conocen la base de datos.
- `SessionLocal.begin()` = transacción: si falla algo, rollback (ej. stock insuficiente).
- Los servicios lanzan `ValueError`/`LookupError`; `main.py` los convierte en respuestas HTTP.
- `waitress` reemplaza al servidor de desarrollo de Flask; Apache solo hace de proxy.
