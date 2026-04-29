@echo off
setlocal

echo Running Godot Snapshot Tool...
echo.
set /p INCLUDE_TRES=Include .tres file contents in the snapshot? (y/N): 

set PY_ARGS=
if /I "%INCLUDE_TRES%"=="y" set PY_ARGS=--include-tres
if /I "%INCLUDE_TRES%"=="yes" set PY_ARGS=--include-tres

python --version >nul 2>nul
if %errorlevel%==0 (
    python "%~dp0make_snapshot.py" %PY_ARGS%
    goto end
)

python3 --version >nul 2>nul
if %errorlevel%==0 (
    python3 "%~dp0make_snapshot.py" %PY_ARGS%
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