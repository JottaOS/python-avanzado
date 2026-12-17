@echo off
REM Genera dist\TiendaClase19.exe (un solo archivo, con icono). Ejecutar con el entorno virtual activo.
cd /d "%~dp0"
if not exist assets\icono.ico python crear_icono.py
flet pack main.py --name TiendaClase19 --icon assets\icono.ico --product-name "Tienda Clase 19" --yes
echo.
echo Listo: dist\TiendaClase19.exe
echo Para el instalador: abrir instalador.iss con Inno Setup y presionar Compile.
