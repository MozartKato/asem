#!/bin/bash

# Cross-platform build script for ASEM Assembler
# Builds binaries for both Linux and Windows

set -e

echo "=== ASEM Assembler Cross-Platform Build ==="
echo

# Check if we're in a virtual environment
if [[ "$VIRTUAL_ENV" != "" ]]; then
    echo "✓ Using virtual environment: $VIRTUAL_ENV"
else
    echo "⚠️  Warning: Not in a virtual environment"
    echo "   Consider using: python -m venv venv && source venv/bin/activate"
fi

# Install dependencies
echo "Installing build dependencies..."
pip install pyinstaller

# Build for current platform (Linux)
echo
echo "Building for Linux x64..."
python3 build.py

# For Windows build, we would need to use Wine or a Windows machine
# For now, provide instructions
echo
echo "=== Windows Build Instructions ==="
echo "To build for Windows, run this on a Windows machine:"
echo "1. Install Python 3.8+ from python.org"
echo "2. Install dependencies: pip install pyinstaller"
echo "3. Run: python build.py"
echo
echo "Or use Wine on Linux:"
echo "1. Install Wine: sudo apt install wine"
echo "2. Install Python in Wine: wine python-installer.exe"
echo "3. Run: wine python build.py"

# Create distribution info
echo
echo "Creating distribution structure..."
mkdir -p dist/releases

# Copy Linux build if it exists
if [ -d "releases" ]; then
    cp -r releases/* dist/releases/
    echo "✓ Linux build copied to dist/releases/"
fi

# Create distribution README
cat > dist/README.md << 'EOF'
# ASEM Assembler - Binary Distributions

## Available Builds

### Linux x64
- `asem-linux-x64/asem` - Linux 64-bit executable
- Tested on Ubuntu 20.04+, should work on most Linux distributions

### Windows x64 (Instructions)
To build Windows version:
1. Download Python from python.org
2. Run: `pip install pyinstaller`
3. Run: `python build.py`

## Usage

### Linux:
```bash
./asem input.asem -b output
./output
```

### Windows:
```cmd
asem.exe input.asem -b output.exe
output.exe
```

## Examples

All builds include example programs in the `examples/` directory.

## Documentation

- `README.md` - Basic usage and features
- `DOCUMENTATION.md` - Detailed documentation
- `USAGE.txt` - Platform-specific usage instructions
EOF

echo "✓ Distribution package created in dist/"
echo
echo "Build summary:"
ls -la dist/releases/ 2>/dev/null || echo "No releases directory found"

echo
echo "🎉 Build process completed!"
echo "   Linux binary: dist/releases/asem-linux-x64/asem"
echo "   Windows: Follow instructions above to build on Windows"
