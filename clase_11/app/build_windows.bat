@echo off
setlocal
cd /d "%~dp0"

if exist .venv-build rmdir /s /q .venv-build
py -3.12 -m venv .venv-build
call .venv-build\Scripts\activate.bat

python -m pip install --upgrade pip
pip install -r requirements-build.txt

python smoke_test.py
if errorlevel 1 goto error

flet pack main.py --name SF6Manager --icon assets\icon.ico --product-name "SF6 Manager" --file-description "Gestor de personajes y movimientos de Street Fighter 6" --product-version "1.0.0" --file-version "1.0.0.0" --company-name "UAA" --hidden-import sqlalchemy.dialects.sqlite.pysqlite --yes -- --clean --exclude-module pandas --exclude-module matplotlib --exclude-module numpy --exclude-module pymysql
if errorlevel 1 goto error

echo.
echo Compilacion terminada.
echo Archivo: dist\SF6Manager.exe
for %%F in ("dist\SF6Manager.exe") do echo Tamano: %%~zF bytes
pause
exit /b 0

:error
echo.
echo Ocurrio un error durante la compilacion.
pause
exit /b 1
