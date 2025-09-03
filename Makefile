# Makefile for ASEM Assembler

# Default target
.PHONY: all test clean examples help build dist release install

all: test

# Run tests
test:
	@echo "=== Running ASEM Tests ==="
	@chmod +x test.sh
	@./test.sh

# Create example programs
examples: examples/hello.asem examples/arithmetic.asem
	@echo "Creating example binaries..."
	python3 asem.py examples/hello.asem -b hello -v
	python3 asem.py examples/arithmetic.asem -b arithmetic -v

# Build binary distributions
build:
	@echo "Building binary distributions..."
	@python3 -m venv venv 2>/dev/null || true
	@. venv/bin/activate && pip install pyinstaller
	@. venv/bin/activate && python3 build.py
	@echo "Linux binary created in releases/asem-linux-x64/"

# Create distribution packages
dist: build
	@echo "Creating distribution packages..."
	@cd releases && tar -czf asem-linux-x64.tar.gz asem-linux-x64/
	@python3 create_windows_package.py
	@echo "Distribution packages:"
	@echo "  - releases/asem-linux-x64.tar.gz"
	@echo "  - releases/asem-windows-x64.zip (placeholder)"

# Create complete release packages
release:
	@echo "Creating complete release packages..."
	@python3 create_release.py
	@echo "Release packages created in release/ directory"

# Clean generated files
clean:
	@echo "Cleaning generated files..."
	rm -f hello hello.o arithmetic arithmetic.o simple demo comprehensive test_*
	rm -rf releases/ dist/ build/ *.spec venv/ release/
	rm -f *.pyc __pycache__/*

# Install (copy to /usr/local/bin)
install:
	@echo "Installing ASEM to /usr/local/bin..."
	sudo cp asem.py /usr/local/bin/asem
	sudo chmod +x /usr/local/bin/asem

# Install from binary
install-binary:
	@echo "Installing from binary..."
	@if [ ! -f "release/linux-x64/asem" ]; then \
		echo "Binary not found. Run 'make release' first."; \
		exit 1; \
	fi
	sudo cp release/linux-x64/asem /usr/local/bin/asem
	@echo "ASEM installed to /usr/local/bin/asem"

# Show help
help:
	@echo "ASEM Assembler Makefile"
	@echo ""
	@echo "Targets:"
	@echo "  all           - Run tests (default)"
	@echo "  test          - Run test suite"
	@echo "  examples      - Build example programs"
	@echo "  build         - Build binary distributions"
	@echo "  dist          - Create distribution packages"
	@echo "  release       - Create complete release packages"
	@echo "  clean         - Remove generated files"
	@echo "  install       - Install Python script system-wide"
	@echo "  install-binary - Install binary system-wide"
	@echo "  help          - Show this help"
	@echo ""
	@echo "Usage:"
	@echo "  python3 asem.py input.asem -o output.o    # Compile to object file"
	@echo "  python3 asem.py input.asem -b output      # Compile to binary"
	@echo "  ./release/linux-x64/asem --help           # Use binary directly"
