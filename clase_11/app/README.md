# SF6 Manager - Tarea Clase 11

Aplicación de escritorio hecha con Flet para gestionar los personajes de
Street Fighter 6 de la Clase 5 y sus movimientos.

## Requisitos de la tarea

- Tabla de la Clase 5: `Character`.
- Tabla nueva relacionada: `Move` (movimientos), con `id_character` como
  clave foránea.
- Dos vistas: **Personajes** y **Movimientos**.
- Base de datos en memoria con la cadena
  `sqlite+pysqlite:///:memory:`.
- Seed automático al iniciar la aplicación.
- Empaquetado como `.exe` de Windows con `flet pack` (PyInstaller).
- Ícono personalizado en `assets/icon.ico`.

## Estructura

```text
app/
├── main.py
├── database/
│   ├── config.py
│   └── seed.py
├── models/
│   ├── character.py
│   └── move.py
├── DAOs/
│   ├── character_dao.py
│   └── move_dao.py
├── services/
│   ├── character_service.py
│   └── move_service.py
├── views/
│   ├── character_view.py
│   └── move_view.py
├── assets/
│   ├── icon.ico
│   └── icon.png
├── requirements.txt
├── requirements-build.txt
├── build_windows.bat
└── smoke_test.py
```

## Modelo de datos

```text
character (1) ───< move (N)

character:
  id, name, type, health, difficulty, max_damage_combo

move:
  id, id_character, name, type, command, damage, startup_frames
```

`id_character` es una clave foránea a `character.id`. No se permite eliminar
un personaje que todavía tenga movimientos asociados.

## Datos en memoria

La cadena de conexión es exactamente:

```python
DATABASE_URL = "sqlite+pysqlite:///:memory:"
```

Se usa `StaticPool` para que todas las sesiones de SQLAlchemy compartan la
misma conexión y, por lo tanto, la misma base en memoria. Los datos se
reinician cada vez que se cierra la aplicación.

El seed carga 11 personajes tomados de `clase_5/data.csv` y 24 movimientos
de prueba. Se ejecuta automáticamente antes de abrir la ventana de Flet.

`pysqlite` es el dialecto de SQLAlchemy que usa el módulo `sqlite3` incluido
en Python. No hace falta instalar un paquete adicional.

## Ejecutar en desarrollo

```bash
cd clase_11/app
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux:
source .venv/bin/activate

pip install -r requirements.txt
python smoke_test.py
python main.py
```

## Compilar el `.exe` en Windows

Desde `clase_11\app`:

```bat
py -3.12 -m venv .venv-build
.venv-build\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements-build.txt
python smoke_test.py
flet pack main.py --name SF6Manager --icon assets\icon.ico --product-name "SF6 Manager" --file-description "Gestor de personajes y movimientos de Street Fighter 6" --product-version "1.0.0" --file-version "1.0.0.0" --company-name "UAA" --hidden-import sqlalchemy.dialects.sqlite.pysqlite --yes -- --clean --exclude-module pandas --exclude-module matplotlib --exclude-module numpy --exclude-module pymysql
```

También se puede ejecutar todo con:

```bat
build_windows.bat
```

El ejecutable queda en `dist\SF6Manager.exe`.

Para ver el tamaño en MB:

```powershell
(Get-Item dist\SF6Manager.exe).Length / 1MB
```

El tamaño esperado es aproximadamente 60-75 MB, por debajo de los 100 MB
pedidos.

## Notas

- PyInstaller no compila de forma cruzada: el `.exe` debe generarse en
  Windows.
- La primera ejecución del `.exe` extrae el cliente de Flet en
  `%USERPROFILE%\.flet`. Puede tardar unos segundos, pero no necesita
  internet.
- Si se necesita ver un error durante el arranque del `.exe`, se puede
  agregar `--debug-console 1` al comando de `flet pack`.
