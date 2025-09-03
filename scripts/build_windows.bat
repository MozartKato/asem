@echo off
REM Build script for Windows
REM Run this on Windows to create Windows executable

echo === ASEM Assembler Windows Build ===
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found. Please install Python from python.org
    pause
    exit /b 1
)

echo Python found, checking pip...
pip --version >nul 2>&1
if errorlevel 1 (
    echo Error: pip not found. Please ensure pip is installed
    pause
    exit /b 1
)

echo Installing PyInstaller...
pip install pyinstaller

echo.
echo Building Windows executable...
python build.py

echo.
echo Windows build completed!
echo Check the releases\asem-windows-x64\ directory for the executable

pause
