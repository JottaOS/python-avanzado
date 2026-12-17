; Script de Inno Setup (https://jrsoftware.org/isdl.php). Requiere haber ejecutado build.bat antes.
[Setup]
AppName=Tienda Clase 19
AppVersion=1.0
DefaultDirName={autopf}\TiendaClase19
DefaultGroupName=Tienda Clase 19
OutputDir=instalador
OutputBaseFilename=Instalar-TiendaClase19
SetupIconFile=assets\icono.ico
UninstallDisplayIcon={app}\TiendaClase19.exe
Compression=lzma
SolidCompression=yes

[Files]
Source: "dist\TiendaClase19.exe"; DestDir: "{app}"; Flags: ignoreversion
; config.json solo se crea la primera vez, para no pisar la configuración del usuario
Source: "config.ejemplo.json"; DestDir: "{app}"; DestName: "config.json"; Flags: onlyifdoesntexist

[Icons]
Name: "{group}\Tienda Clase 19"; Filename: "{app}\TiendaClase19.exe"
Name: "{autodesktop}\Tienda Clase 19"; Filename: "{app}\TiendaClase19.exe"

[Run]
Filename: "{app}\TiendaClase19.exe"; Description: "Abrir Tienda Clase 19"; Flags: nowait postinstall skipifsilent
