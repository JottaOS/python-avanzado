@echo off
REM Inicia la API y el cliente web (cada uno en su ventana). Ejecutar desde la carpeta Clase 19.
REM Supone que el .venv est? en la carpeta Clase 19 o en la carpeta padre.

cd /d %~dp0
cls
echo ============================================
echo Iniciando servidores (API y Cliente Web)...
echo ============================================
echo.

REM Detectar ubicaci?n del venv
if exist ".venv\Scripts\activate.bat" (
    set "VENV=.venv\Scripts"
    echo Venv encontrado en: .venv
) else if exist "..\.venv\Scripts\activate.bat" (
    set "VENV=..\.venv\Scripts"
    echo Venv encontrado en: ..\venv
) else (
    echo ERROR: No se encuentra el venv. Inst?lalo en la carpeta Clase 19 o en la carpeta padre.
    pause
    exit /b 1
)

echo.
REM API en puerto 8000
echo [1/2] Iniciando API (waitress puerto 8000)...
start "API - waitress :8000" cmd /k "call "%VENV%\activate.bat" && cd /d "%~dp0API" && python serve.py"

timeout /t 1

REM Cliente web en puerto 8001, con API en http://localhost/api (a trav?s de Apache)
echo [2/2] Iniciando Cliente Web (waitress puerto 8001)...
start "Cliente Web - waitress :8001" cmd /k "call "%VENV%\activate.bat" && cd /d "%~dp0Cliente Web" && set "API_URL=http://localhost/api" && python serve.py"

timeout /t 2
echo.
echo ============================================
echo Servidores iniciados. Acceder a:
echo   - Web (Apache):   http://localhost/tienda/
echo   - Web (directo):  http://127.0.0.1:8001/tienda/
echo   - API (Apache):   http://localhost/api/
echo   - API (directo):  http://127.0.0.1:8000/api/
echo.
echo Cierra esta ventana cuando termines.
echo ============================================
