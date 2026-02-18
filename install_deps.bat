@echo off
cd /d "%~dp0"
echo Installing dependencies into .venv...
.venv\Scripts\python.exe -m pip install -r requirements.txt
if %ERRORLEVEL% equ 0 (
    echo Done. Run run_app.bat to start the app.
) else (
    echo Install failed.
)
pause
