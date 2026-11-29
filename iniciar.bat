@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Creando entorno virtual...
    where py >nul 2>&1
    if not errorlevel 1 (
        py -3 -m venv .venv
    ) else (
        python -m venv .venv
    )
    if not exist ".venv\Scripts\python.exe" (
        echo No se pudo crear el entorno virtual. Instala Python 3 y vuelve a intentarlo.
        pause
        exit /b 1
    )
)

if exist "mail.env" (
    echo Configuracion SMTP cargada desde mail.env
) else (
    echo Nota: mail.env no existe. Los correos quedaran deshabilitados.
)

".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo No se pudieron instalar las dependencias.
    pause
    exit /b 1
)

start "" http://127.0.0.1:5000
".venv\Scripts\python.exe" run.py

if errorlevel 1 (
    echo La aplicacion se detuvo con un error.
    pause
)
