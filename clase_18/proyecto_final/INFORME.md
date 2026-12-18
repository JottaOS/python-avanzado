# Informe técnico – Tienda de vinilos

Proyecto final de Python Avanzado: aplicación web con Flask para gestionar una tienda de música
que vende discos de vinilo.

## 1. Problema

Una tienda de vinilos maneja un catálogo con artistas, géneros, condición (nuevo o usado), precio
y stock, y registra ventas a sus clientes. Llevar esa información en planillas sueltas genera
errores frecuentes: se venden discos sin stock, el stock no se actualiza después de cada venta,
los totales y el IVA se calculan a mano y es difícil encontrar un disco o las compras de un
cliente.

## 2. Objetivos

**General:** brindar un sistema web que centralice el catálogo, los clientes y las ventas de la
tienda.

**Específicos:**

- Restringir el acceso a usuarios autenticados, con contraseñas almacenadas como hash.
- Administrar vinilos, artistas, géneros y clientes con operaciones de alta, consulta,
  modificación y baja.
- Registrar ventas con varios vinilos, descontando el stock automáticamente y calculando
  descuentos, IVA y totales.
- Permitir localizar registros mediante búsquedas y filtros.
- Impedir operaciones que dejen los datos inconsistentes (stock negativo, borrar registros en uso,
  datos duplicados o inválidos).

## 3. Funcionalidades

| Módulo | Funcionalidades |
| --- | --- |
| Autenticación | Inicio y cierre de sesión. Un `before_request` redirige al login cualquier página sin sesión. Contraseñas con hash de Werkzeug. |
| Inicio | Accesos a cada módulo, cantidad y total de ventas del día, vinilos activos con stock bajo. |
| Vinilos | CRUD. Búsqueda por título, artista o sello; filtros por género, condición y precio máximo. Estado activo/inactivo. |
| Artistas | CRUD. Búsqueda por nombre o país. Muestra cuántos vinilos tiene cada uno. Nombre único. |
| Géneros | CRUD. Búsqueda por nombre. Muestra cuántos vinilos tiene cada uno. Nombre único. |
| Clientes | CRUD. Búsqueda por nombre, documento o email; filtro por estado. Documento único, validación de email y teléfono. Acceso directo a sus ventas. |
| Ventas | Registro con varios ítems (filas dinámicas con JavaScript y total estimado en pantalla). Listado con búsqueda por cliente y rango de fechas. Detalle con líneas y totales. |

### Reglas de negocio

- **Stock:** solo se venden vinilos activos y sin superar el stock disponible. Al registrar la
  venta se descuenta el stock de cada vinilo.
- **Transacción única:** la venta, sus detalles y la actualización de stock se guardan en un solo
  `commit`. Si cualquier validación falla, la sesión se cierra sin guardar nada.
- **Precios e IVA:** los precios incluyen IVA 10 %. Por cada línea:
  `subtotal = precio × cantidad`, `total = subtotal − descuento`, `IVA = total / 11`. La cabecera
  de la venta suma los valores de sus líneas.
- **Descuentos:** se cargan en guaraníes por línea; no pueden ser negativos ni superar el subtotal.
- **Clientes:** solo los clientes activos pueden comprar.
- **Integridad:** no se eliminan artistas o géneros con vinilos, ni clientes o vinilos con ventas;
  el sistema muestra un mensaje y sugiere marcarlos como inactivos. Las ventas no se modifican ni
  se eliminan, para conservar el historial.

## 4. Modelo de datos

```mermaid
erDiagram
    ARTISTA ||--o{ VINILO : graba
    GENERO ||--o{ VINILO : clasifica
    CLIENTE ||--o{ VENTA : realiza
    USUARIO ||--o{ VENTA : registra
    VENTA ||--|{ DETALLE_VENTA : contiene
    VINILO ||--o{ DETALLE_VENTA : aparece

    ARTISTA {
        int id_artista PK
        string nombre UK
        string pais
    }
    GENERO {
        int id_genero PK
        string nombre UK
    }
    VINILO {
        int id_vinilo PK
        int id_artista FK
        int id_genero FK
        string titulo
        int anio
        string sello
        string condicion
        decimal precio_venta
        int stock
        bool estado
    }
    CLIENTE {
        int id_cliente PK
        string nombre_completo
        string documento UK
        string email
        string telefono
        string direccion
        bool estado
        date fecha_registro
    }
    USUARIO {
        int id_usuario PK
        string username UK
        string password "hash"
    }
    VENTA {
        int id_venta PK
        int id_cliente FK
        int id_usuario FK
        decimal subtotal
        decimal descuento
        decimal iva
        decimal total
        date fecha_venta
    }
    DETALLE_VENTA {
        int id_detalle PK
        int id_venta FK
        int id_vinilo FK
        int cantidad
        decimal precio_unitario
        decimal subtotal
        decimal descuento
        decimal iva
    }
```

**Relaciones:**

- Un **artista** graba muchos **vinilos**; cada vinilo pertenece a un artista (1:N).
- Un **género** clasifica muchos **vinilos** (1:N).
- Un **cliente** realiza muchas **ventas** y un **usuario** registra muchas ventas (1:N).
- Una **venta** contiene uno o más **detalles**; cada detalle referencia un **vinilo**. La tabla
  `detalle_ventas` resuelve la relación N:M entre ventas y vinilos, y guarda el precio unitario
  del momento de la venta para que un cambio de precio posterior no altere el historial.

Las relaciones se definen con `ForeignKey` y `relationship()` de SQLAlchemy. En SQLite las claves
foráneas se activan en cada conexión (`PRAGMA foreign_keys=ON`, en `app/database.py`).

## 5. Arquitectura

El proyecto separa presentación, lógica de negocio y acceso a datos:

```text
Navegador → routes/ (Blueprints) → services/ (validaciones y reglas) → DAOs/ (consultas) → models/ → base de datos
                ↓
          templates/ (Jinja2 + Bootstrap)
```

| Capa | Carpeta | Responsabilidad |
| --- | --- | --- |
| Presentación | `app/routes/`, `app/templates/` | Un Blueprint por módulo: lee el formulario o la URL, llama al servicio y elige la plantilla o redirección. Mensajes con `flash`. |
| Negocio | `app/services/` | Valida datos (`ValueError` con mensajes claros), aplica las reglas de negocio y abre la sesión de base de datos. |
| Datos | `app/DAOs/` | Consultas con SQLAlchemy 2.0 (`select`, `joinedload`, `selectinload`), altas, cambios y bajas. |
| Modelos | `app/models/` | Entidades mapeadas con `Mapped` / `mapped_column` y sus relaciones. |

**Manejo de errores:**

- Los servicios lanzan `ValueError`; las rutas lo capturan y muestran el mensaje en el formulario
  sin perder lo cargado.
- Las `IntegrityError` de la base (duplicados o claves foráneas) se traducen a mensajes legibles.
- Manejadores globales para 404, 405, 500 y `OperationalError` (base no inicializada), con
  plantillas propias.
- Validaciones en el navegador (`required`, `min`, `maxlength`, `type="email"`, `pattern`) que se
  repiten en el servidor, porque las del navegador se pueden saltear.

**Configuración:** `SECRET_KEY`, `DATABASE_URL`, el usuario inicial, `DEBUG` y `PORT` se leen de
variables de entorno con `python-dotenv` (`.env`, documentado en `.env.example`).
`crear_tablas.py` crea las tablas, el usuario administrador y datos de ejemplo, incluida una venta
registrada con el mismo servicio que usa la aplicación.

## 6. Tecnologías y herramientas

| Tecnología | Uso |
| --- | --- |
| Python 3.12 | Lenguaje principal |
| Flask 3.1 | Framework web, Blueprints, sesiones, mensajes flash |
| Jinja2 | Plantillas, herencia (`base.html`), macros y filtros propios (`gs`) |
| SQLAlchemy 2.0 (ORM) | Modelos, relaciones, consultas y transacciones |
| SQLite | Motor de base de datos (se puede cambiar con `DATABASE_URL`) |
| Werkzeug | Hash y verificación de contraseñas |
| python-dotenv | Carga de variables de entorno |
| Bootstrap 5.3 | Interfaz y diseño adaptable |
| JavaScript | Filas dinámicas y total estimado en el formulario de ventas |
| Git | Control de versiones |
| Ruff | Linter y formateador |

## 7. Fuentes utilizadas

- Material y ejemplos de las clases de Python Avanzado.
- Documentación de Flask: <https://flask.palletsprojects.com/en/stable/>
- Documentación de SQLAlchemy 2.0 (ORM): <https://docs.sqlalchemy.org/en/20/orm/>
- Documentación de Jinja2: <https://jinja.palletsprojects.com/en/stable/>
- Werkzeug, utilidades de seguridad: <https://werkzeug.palletsprojects.com/en/stable/utils/#module-werkzeug.security>
- Documentación de Bootstrap 5.3: <https://getbootstrap.com/docs/5.3/>
- MDN Web Docs, elemento `<template>` y validación de formularios: <https://developer.mozilla.org/>
