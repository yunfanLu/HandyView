@echo off
REM HandyView launcher (shows a console window with logs)
REM You can also drag an image / folder onto this .bat file.
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo [HandyView] Virtual environment not found, creating one ...
    where uv >nul 2>nul
    if errorlevel 1 (
        echo [HandyView] uv not found. Please install uv first:
        echo     powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
        pause
        exit /b 1
    )
    uv venv --python cpython-3.12.15-windows-aarch64-none .venv
    uv pip install --python .venv\Scripts\python.exe -r requirements.txt
)

".venv\Scripts\python.exe" -m handyview.handyviewer %*
if errorlevel 1 pause
