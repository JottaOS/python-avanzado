# Tienda de vinilos

Sistema web de gestión para una tienda de música que vende vinilos. Proyecto final de Python Avanzado.

## Instalación y ejecución

Requiere Python 3.12.

```bash
python3.12 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # Completar SECRET_KEY y ADMIN_PASSWORD
python crear_tablas.py           # Crea tablas, usuario inicial y datos de ejemplo
python run.py
```

Abrir <http://127.0.0.1:5001> e ingresar con `ADMIN_USERNAME` y `ADMIN_PASSWORD`.

Para generar una `SECRET_KEY`: `python -c "import secrets; print(secrets.token_hex(32))"`.

`crear_tablas.py` no modifica tablas existentes. Si cambiás un modelo durante el desarrollo, borrá
`tienda_vinilos.db` (se pierden los datos) y volvé a ejecutarlo.

## Arquitectura

| Carpeta | Responsabilidad |
| --- | --- |
| `app/main.py` | Aplicación Flask, registro de Blueprints y manejo de errores |
| `app/routes/` | Blueprints: reciben la petición y eligen la respuesta |
| `app/templates/` | Presentación con Jinja2 y Bootstrap |
| `app/services/` | Validaciones y reglas de negocio |
| `app/DAOs/` | Consultas y transacciones con SQLAlchemy |
| `app/models/` | Entidades y relaciones |

## Modelo de datos

```mermaid
erDiagram
    ARTISTA ||--o{ VINILO : graba
    GENERO ||--o{ VINILO : clasifica
    CLIENTE ||--o{ VENTA : realiza
    USUARIO ||--o{ VENTA : registra
    VENTA ||--|{ DETALLE_VENTA : contiene
    VINILO ||--o{ DETALLE_VENTA : aparece
```

## Funcionalidades

- Inicio y cierre de sesión; todas las páginas exigen sesión iniciada.
- Inicio con ventas del día y vinilos con stock bajo.
- Vinilos, artistas, géneros y clientes: alta, consulta, modificación, baja y búsqueda.
- Ventas: registro, listado con filtros por cliente y fechas, y detalle.

### Reglas de negocio

- Los precios incluyen IVA 10 %: el IVA de cada línea es `(subtotal − descuento) / 11`.
- El descuento se carga en guaraníes por línea y no puede superar el subtotal de la línea.
- Solo se venden vinilos activos, a clientes activos y sin superar el stock. La venta y el
  descuento de stock se guardan en una única transacción: si algo falla, no se guarda nada.
- Las ventas no se modifican ni se eliminan.
- No se pueden eliminar artistas, géneros, clientes ni vinilos que estén en uso; los clientes y
  vinilos se pueden marcar como inactivos.

El informe técnico está en [INFORME.md](INFORME.md).
