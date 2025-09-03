#!/usr/bin/env python3
"""
Build script for ASEM Assembler
Creates standalone executables for Windows and Linux
"""

import os
import sys
import subprocess
import shutil
import platform
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run command and return success status"""
    print(f"Running: {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, check=True, 
                              capture_output=True, text=True)
        print(f"✓ Success: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error: {e.stderr}")
        return False

def install_pyinstaller():
    """Install PyInstaller if not available"""
    print("Checking PyInstaller installation...")
    try:
        import PyInstaller
        print("✓ PyInstaller already installed")
        return True
    except ImportError:
        print("Installing PyInstaller...")
        return run_command(f"{sys.executable} -m pip install pyinstaller")

def create_spec_file():
    """Create PyInstaller spec file for ASEM"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['asem.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('examples/*.asem', 'examples'),
        ('README.md', '.'),
        ('LICENSE', '.'),
        ('DOCUMENTATION.md', '.'),
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='asem',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    coerce_to_unicode=False,
    icon=None,
)
'''
    
    with open('asem.spec', 'w') as f:
        f.write(spec_content)
    print("✓ Created asem.spec file")

def build_executable():
    """Build the executable using PyInstaller"""
    print(f"Building executable for {platform.system()}...")
    
    # Create spec file
    create_spec_file()
    
    # Build with PyInstaller
    cmd = "pyinstaller --clean asem.spec"
    if not run_command(cmd):
        return False
    
    return True

def create_release_package():
    """Create release package with documentation"""
    system = platform.system().lower()
    arch = platform.machine().lower()
    
    if arch == 'x86_64':
        arch = 'x64'
    elif arch in ['i386', 'i686']:
        arch = 'x86'
    
    release_name = f"asem-{system}-{arch}"
    release_dir = f"releases/{release_name}"
    
    # Create release directory
    os.makedirs(release_dir, exist_ok=True)
    
    # Copy executable
    exe_name = "asem.exe" if system == "windows" else "asem"
    exe_src = f"dist/{exe_name}"
    exe_dst = f"{release_dir}/{exe_name}"
    
    if os.path.exists(exe_src):
        shutil.copy2(exe_src, exe_dst)
        print(f"✓ Copied executable to {exe_dst}")
    else:
        print(f"✗ Executable not found: {exe_src}")
        return False
    
    # Copy documentation and examples
    files_to_copy = [
        'README.md',
        'LICENSE',
        'DOCUMENTATION.md',
    ]
    
    for file in files_to_copy:
        if os.path.exists(file):
            shutil.copy2(file, release_dir)
    
    # Copy examples directory
    if os.path.exists('examples'):
        shutil.copytree('examples', f"{release_dir}/examples", dirs_exist_ok=True)
    
    # Create usage instructions
    usage_content = f"""# ASEM Assembler - {release_name.upper()}

## Quick Start

### Windows:
```cmd
asem.exe input.asem -b output.exe
output.exe
```

### Linux:
```bash
./asem input.asem -b output
./output
```

## Examples

Try the included examples:
```bash
# Windows
asem.exe examples/hello.asem -b hello.exe
hello.exe

# Linux  
./asem examples/hello.asem -b hello
./hello
```

## Full Documentation

See README.md and DOCUMENTATION.md for complete documentation.

## Support

- GitHub: [Your Repository URL]
- License: MIT (see LICENSE file)
"""
    
    with open(f"{release_dir}/USAGE.txt", 'w') as f:
        f.write(usage_content)
    
    print(f"✓ Created release package: {release_dir}")
    return release_dir

def main():
    """Main build process"""
    print("=== ASEM Assembler Build Script ===")
    print(f"Building for: {platform.system()} {platform.machine()}")
    print()
    
    # Install PyInstaller
    if not install_pyinstaller():
        print("Failed to install PyInstaller")
        sys.exit(1)
    
    # Build executable
    if not build_executable():
        print("Failed to build executable")
        sys.exit(1)
    
    # Create release package
    release_dir = create_release_package()
    if not release_dir:
        print("Failed to create release package")
        sys.exit(1)
    
    print(f"\n🎉 Build successful!")
    print(f"Release package: {release_dir}")
    print(f"Executable size: {os.path.getsize(f'{release_dir}/asem' if platform.system() != 'Windows' else f'{release_dir}/asem.exe') / 1024 / 1024:.1f} MB")

if __name__ == '__main__':
    main()
