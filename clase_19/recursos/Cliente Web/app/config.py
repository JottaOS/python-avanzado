import os

# URL base de la API. Con Apache: http://localhost/api  |  directo a waitress: http://127.0.0.1:8000/api
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/api")
SECRET_KEY = os.getenv("SECRET_KEY", "clave-de-ejemplo-cambiar-en-produccion")
