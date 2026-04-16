@echo off
setlocal

echo Running Godot Snapshot Tool...
echo.

REM Try python (avoid Microsoft Store alias issues)
python --version >nul 2>nul
if %errorlevel%==0 (
    python "%~dp0make_snapshot.py"
    goto end
)

REM Try python3
python3 --version >nul 2>nul
if %errorlevel%==0 (
    python3 "%~dp0make_snapshot.py"
    goto end
)

echo.
echo ERROR: Python is not properly installed.
echo.
echo Please install Python from:
echo https://www.python.org/downloads/
echo.
echo IMPORTANT: Enable "Add Python to PATH"
echo.

:end
echo.
pause