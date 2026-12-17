# Quick Start – Tienda Clase 19

## Preparación (primera vez)
```
# 1. Instalar dependencias
pip install -r API/requirements.txt -r "Cliente Web/requirements.txt" -r "Cliente Flet/requirements.txt"

# 2. Crear base de datos
cd API
python crear_tablas.py

# 3. Volver a la carpeta Clase 19
cd ..
```

## Iniciar (cada vez que uses)
```
1. Panel de XAMPP:
   - Inicia MySQL (base de datos)
   - Inicia Apache (proxy inverso)

2. Ejecuta (en carpeta Clase 19):
   iniciar_servidores.bat
   
3. Espera 3 segundos y abre en tu navegador:
   http://localhost/tienda/   ← Cliente Web
```

## Verificar que todo funciona
```
Ejecuta:
  diagnosticar.bat    ← te dice si hay problemas
  probar_api.bat      ← prueba los endpoints
```

## URLs
| Acceso | URL | Qué es |
|--------|-----|--------|
| **Vía Apache** | http://localhost/tienda/ | Cliente web (normal, recomendado) |
|  | http://localhost/api/productos | API (JSON) |
| **Directo (sin Apache)** | http://127.0.0.1:8001/tienda | Cliente web (si Apache no funciona) |
|  | http://127.0.0.1:8000/api/productos | API (si Apache no funciona) |

## Si no funciona
1. Verifica que Apache tiene `mod_proxy` descomentado en `httpd.conf`
2. Verifica que `httpd-vhosts.conf` tiene la configuración de proxy (ver `apache/tienda.conf`)
3. Reinicia Apache desde el panel de XAMPP
4. Ejecuta `diagnosticar.bat` para ver qué falta

## Explicación para alumnos
- **API** = servidor Flask que maneja la base de datos MySQL (puerto 8000)
- **Cliente Web** = otro servidor Flask que muestra formularios (puerto 8001)
- **Apache** = reenvía las peticiones de un único dominio (`localhost`) a los dos servidores
- **waitress** = servidor WSGI que reemplaza al servidor de desarrollo de Flask (apto para producción)

El cliente web y la API NO se conocen entre sí directamente; se comunican por HTTP.
Si la API falla, el cliente web muestra "Error de conexión".
