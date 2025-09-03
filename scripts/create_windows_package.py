# Windows Build Simulation (for demonstration)
# Since we don't have Windows environment, we'll create the expected structure

import os
import shutil
import zipfile
from pathlib import Path

def create_windows_package():
    """Create simulated Windows package structure"""
    
    print("Creating Windows package simulation...")
    
    # Create Windows release directory
    win_dir = "releases/asem-windows-x64"
    os.makedirs(win_dir, exist_ok=True)
    
    # Copy documentation files
    files_to_copy = [
        "../README.md",
        "../LICENSE", 
        "../DOCUMENTATION.md",
        "../examples"
    ]
    
    for file_path in files_to_copy:
        src = file_path
        if os.path.isdir(src):
            if os.path.exists(f"{win_dir}/examples"):
                shutil.rmtree(f"{win_dir}/examples")
            shutil.copytree(src, f"{win_dir}/examples")
        elif os.path.exists(src):
            shutil.copy2(src, win_dir)
    
    # Create Windows-specific files
    usage_content = """# ASEM Assembler - Windows x64

## Quick Start

```cmd
asem.exe input.asem -b output.exe
output.exe
```

## Examples

```cmd
asem.exe examples\\hello.asem -b hello.exe
hello.exe

asem.exe examples\\simple.asem -b simple.exe  
simple.exe
echo %ERRORLEVEL%
```

## Installation

1. Extract asem-windows-x64.zip
2. (Optional) Add to PATH for system-wide access
3. Run asem.exe --help to verify

## Building from Source

On Windows:
1. Install Python 3.8+ from python.org
2. Run: pip install pyinstaller
3. Run: python build.py

The actual asem.exe would be here if built on Windows.
This is a placeholder for demonstration.
"""
    
    with open(f"{win_dir}/USAGE.txt", "w") as f:
        f.write(usage_content)
    
    # Create placeholder executable info
    placeholder_info = """PLACEHOLDER FOR WINDOWS EXECUTABLE

To create the actual Windows executable:

1. Set up Windows environment (physical machine, VM, or Wine)
2. Install Python 3.8+
3. Install PyInstaller: pip install pyinstaller
4. Run: python build.py

Expected result:
- asem.exe (~8-10 MB)
- All dependencies bundled
- No installation required
- Compatible with Windows 10+ x64

Build command that would be used:
pyinstaller --onefile --name asem --distpath releases/asem-windows-x64 asem.py
"""
    
    with open(f"{win_dir}/BUILD_INSTRUCTIONS.txt", "w") as f:
        f.write(placeholder_info)
    
    # Create install batch file
    install_bat = """@echo off
echo ASEM Assembler Windows Installer
echo.

set INSTALL_DIR=%ProgramFiles%\\ASEM
set BINARY_NAME=asem.exe

echo Installing ASEM to %INSTALL_DIR%...

if not exist "%BINARY_NAME%" (
    echo Error: asem.exe not found in current directory
    echo Make sure you're running this from the ASEM directory
    pause
    exit /b 1
)

mkdir "%INSTALL_DIR%" 2>nul
copy "%BINARY_NAME%" "%INSTALL_DIR%\\%BINARY_NAME%"

echo.
echo Installation complete!
echo Add %INSTALL_DIR% to your PATH to use 'asem' command globally
echo.
echo Test with: "%INSTALL_DIR%\\asem.exe" --help
pause
"""
    
    with open(f"{win_dir}/install.bat", "w") as f:
        f.write(install_bat)
    
    print(f"✓ Windows package structure created in {win_dir}")
    return win_dir

def create_zip_package(win_dir):
    """Create ZIP archive for Windows distribution"""
    
    zip_path = "releases/asem-windows-x64.zip"
    
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # Add all files from Windows directory
        for root, dirs, files in os.walk(win_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, "releases")
                zipf.write(file_path, arcname)
    
    print(f"✓ Windows ZIP package created: {zip_path}")
    return zip_path

if __name__ == "__main__":
    print("=== Windows Package Creator ===")
    
    # Change to project root
    os.chdir("..")
    
    # Create Windows package
    win_dir = create_windows_package()
    
    # Create ZIP
    zip_path = create_zip_package(win_dir)
    
    # Show results
    print("\nWindows package contents:")
    for root, dirs, files in os.walk(win_dir):
        level = root.replace(win_dir, '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 2 * (level + 1)
        for file in files:
            print(f"{subindent}{file}")
    
    print(f"\nZIP file size: {os.path.getsize(zip_path) / 1024:.1f} KB")
    print("Note: This is a placeholder package. Run on Windows to create actual executable.")
