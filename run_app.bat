@echo off
REM Запуск Streamlit без активации venv (обходит политику выполнения PowerShell)
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe -m streamlit run app.py %*
) else (
    python -m streamlit run app.py %*
)
