# Contributing to ASEM Assembler

Thank you for your interest in contributing to ASEM Assembler! This document provides guidelines and information for contributors.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)
- [Code Style](#code-style)
- [Documentation](#documentation)
- [Release Process](#release-process)

## Code of Conduct

This project adheres to a code of conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to the project maintainers.

### Our Standards

- **Be respectful**: Treat everyone with respect and kindness
- **Be inclusive**: Welcome contributors of all backgrounds and experience levels  
- **Be collaborative**: Work together and help each other learn
- **Be constructive**: Provide helpful feedback and suggestions
- **Be patient**: Remember that everyone is learning

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Basic knowledge of assembly language
- Familiarity with x86-64 architecture (helpful but not required)

### Project Structure

```
asem-assembler/
├── src/                    # Source code
│   ├── asem.py            # Main assembler
│   ├── asem_advanced.py   # Advanced features
│   └── asem_portable.py   # Portable wrapper
├── examples/              # Example assembly files
├── tests/                 # Test files
├── scripts/               # Build and utility scripts
├── docs/                  # Documentation
└── .github/              # GitHub templates and workflows
```

## Development Setup

1. **Fork and clone the repository**:
   ```bash
   git clone https://github.com/yourusername/asem-assembler.git
   cd asem-assembler
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install development dependencies**:
   ```bash
   pip install -e ".[dev]"
   ```

4. **Verify the setup**:
   ```bash
   python -m pytest tests/
   cd tests && bash test.sh
   ```

## Making Changes

### Branch Naming

Use descriptive branch names:
- `feature/add-jump-instructions`
- `bugfix/fix-label-resolution`
- `docs/update-readme`
- `refactor/cleanup-parser`

### Commit Messages

Follow conventional commit format:
```
type(scope): brief description

Longer description if needed

Fixes #123
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Examples:
```
feat(parser): add support for conditional jumps

Add je, jne, jl, jg instructions with proper encoding
for x86-64 conditional branching.

Fixes #45

fix(lexer): handle escaped quotes in strings

The lexer now properly handles escaped quotes within
string literals, fixing compilation of strings with
embedded quotes.

Fixes #67
```

## Testing

### Running Tests

```bash
# Run Python unit tests
pytest tests/ -v

# Run integration tests
cd tests && bash test.sh

# Run with coverage
pytest tests/ --cov=src/ --cov-report=html
```

### Adding Tests

1. **Unit tests**: Add to `tests/test_*.py`
2. **Integration tests**: Add examples to `examples/` and update `tests/test.sh`
3. **Edge cases**: Test error conditions and boundary cases

Example test:
```python
def test_mov_instruction():
    """Test MOV instruction encoding"""
    assembler = Assembler()
    
    # Test immediate to register
    result = assembler._encode_mov(['rax', '42'])
    expected = b'\x48\xb8\x2a\x00\x00\x00\x00\x00\x00\x00'
    assert result == expected
```

## Submitting Changes

1. **Create a pull request** from your fork
2. **Fill out the PR template** completely
3. **Ensure all tests pass** (CI will run automatically)
4. **Respond to review feedback** promptly
5. **Update your branch** if requested

### PR Checklist

- [ ] Tests pass locally
- [ ] New code has tests
- [ ] Documentation updated (if needed)
- [ ] CHANGELOG.md updated (if applicable)
- [ ] No breaking changes (or clearly documented)

## Code Style

### Python Style

- Follow PEP 8 guidelines
- Use type hints for function parameters and returns
- Maximum line length: 88 characters
- Use `black` for formatting: `black src/`
- Use `flake8` for linting: `flake8 src/`

### Code Organization

```python
# Imports: standard library, third-party, local
import sys
from typing import List

from external_lib import something

from .local_module import function

class MyClass:
    """Class docstring."""
    
    def __init__(self):
        """Constructor docstring."""
        pass
    
    def method(self, param: str) -> bool:
        """Method docstring.
        
        Args:
            param: Description of parameter
            
        Returns:
            Description of return value
        """
        return True
```

### Assembly Code Style

Example files should follow NASM conventions:
```assembly
section .data
    msg db 'Hello, World!', 10, 0    ; String with newline and null terminator
    
section .text
    global _start
    
_start:
    ; Write system call
    mov rax, 1          ; sys_write
    mov rdi, 1          ; stdout
    mov rsi, msg        ; message address
    mov rdx, 13         ; message length
    syscall             ; invoke system call
    
    ; Exit system call
    mov rax, 60         ; sys_exit
    mov rdi, 0          ; exit status
    syscall
```

## Documentation

### Code Documentation

- Use docstrings for all public functions and classes
- Include type hints
- Document complex algorithms and edge cases

### User Documentation

- Update `README.md` for user-facing changes
- Update `docs/DOCUMENTATION.md` for syntax changes
- Add examples for new features

### Example Format

When adding new examples:
```assembly
; Brief description of what this example demonstrates
; Author: Your Name
; Date: YYYY-MM-DD

section .data
    ; Data declarations with comments
    
section .text
    global _start
    
_start:
    ; Clear, commented assembly code
    ; Explain non-obvious instructions
```

## Areas for Contribution

### High Priority
- [ ] Add more x86-64 instructions (ADD, SUB, MUL, etc.)
- [ ] Improve error messages and reporting
- [ ] Add more addressing modes
- [ ] Implement proper linking and relocation

### Medium Priority
- [ ] Add floating-point instruction support
- [ ] Implement preprocessor directives
- [ ] Add debugging symbol generation
- [ ] Create VS Code extension

### Low Priority
- [ ] Add other architecture support (ARM, RISC-V)
- [ ] Create GUI version
- [ ] Add optimization passes
- [ ] Implement macro system

### Documentation
- [ ] Video tutorials
- [ ] More examples
- [ ] Architecture documentation
- [ ] Porting guide for other assemblers

## Release Process

1. **Version bump** in `src/asem.py` and `setup.py`
2. **Update CHANGELOG.md** with new features and fixes
3. **Create release PR** to main branch
4. **Tag release** after merge: `git tag v1.1.0`
5. **GitHub Actions** will automatically build and publish

## Getting Help

- **Documentation**: Check `docs/` directory first
- **Examples**: Look at `examples/` for usage patterns  
- **Issues**: Search existing issues on GitHub
- **Discussions**: Start a discussion for questions
- **Discord/Chat**: [Link to community chat if available]

## Recognition

Contributors will be:
- Listed in `CONTRIBUTORS.md`
- Mentioned in release notes
- Credited in documentation (if significant contributions)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to ASEM Assembler! Your help makes this project better for everyone. 🎉
