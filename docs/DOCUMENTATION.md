# ASEM Assembler - Documentation

## Overview

ASEM adalah assembler sederhana untuk file `.asem` dengan sintaks yang mirip dengan NASM (Netwide Assembler). Assembler ini dapat menghasilkan file objek (`.o`) atau langsung mengkompilasi ke file binary executable.

## Features

- ✅ Sintaks mirip NASM
- ✅ Support untuk x86-64 assembly
- ✅ Output ke file objek (.o)
- ✅ Output langsung ke binary executable (ELF64)
- ✅ Support untuk sections (.data, .text, dll)
- ✅ Support untuk labels dan jumps
- ✅ Support untuk data declarations (db, dw, dd, dq)
- ✅ Support untuk directives (section, global, extern)
- ✅ Basic instruction set (mov, syscall, int, nop, ret, hlt)

## Installation

```bash
# Clone atau download project
git clone /path/to/asem
cd asem

# Make executable
chmod +x asem.py

# Atau install system-wide
make install
```

## Usage

### Basic Usage

```bash
# Compile ke object file
python3 asem.py input.asem -o output.o

# Compile langsung ke binary
python3 asem.py input.asem -b output

# Dengan verbose output
python3 asem.py input.asem -b output -v

# Show help
python3 asem.py --help
```

### Menggunakan Makefile

```bash
make test      # Run test suite
make examples  # Build contoh programs
make clean     # Bersihkan generated files
make install   # Install system-wide
make help      # Show help
```

## Syntax

### Sections

```assembly
section .data     ; Data section
section .text     ; Code section
section .bss      ; Uninitialized data
```

### Labels

```assembly
_start:           ; Label definition
    mov rax, 1
    
loop_start:       ; Another label
    ; code here
    jmp loop_start ; Jump to label
```

### Directives

```assembly
global _start     ; Make symbol global
extern printf     ; External symbol reference

db 'Hello', 0     ; Define bytes
dw 1234          ; Define word (16-bit)
dd 12345678      ; Define doubleword (32-bit)  
dq 1234567890    ; Define quadword (64-bit)
```

### Instructions

#### Data Movement
```assembly
mov rax, 42      ; Load immediate value
mov rdi, rax     ; Move register to register
```

#### System Calls
```assembly
syscall          ; Invoke system call
int 0x80         ; Software interrupt
```

#### Control Flow
```assembly
jmp label        ; Unconditional jump
je label         ; Jump if equal
jne label        ; Jump if not equal
call function    ; Function call
ret              ; Return
```

#### Basic Operations
```assembly
nop              ; No operation
hlt              ; Halt processor
```

### Comments

```assembly
; This is a comment
mov rax, 1       ; End-of-line comment
```

### Number Formats

```assembly
mov rax, 42      ; Decimal
mov rax, 0x2A    ; Hexadecimal
mov rax, 0b101010 ; Binary
```

## Examples

### Hello World Program

```assembly
section .data
    msg db 'Hello, World!', 10, 0

section .text
    global _start

_start:
    ; Write system call
    mov rax, 1          ; sys_write
    mov rdi, 1          ; stdout
    mov rsi, msg        ; message
    mov rdx, 13         ; length
    syscall
    
    ; Exit system call
    mov rax, 60         ; sys_exit
    mov rdi, 0          ; exit status
    syscall
```

### Simple Exit Program

```assembly
section .text
    global _start

_start:
    mov rax, 60         ; sys_exit
    mov rdi, 42         ; exit code
    syscall
```

## Supported Instructions

### Currently Implemented

- `mov dst, src` - Move data
- `syscall` - System call
- `int imm` - Software interrupt
- `nop` - No operation
- `ret` - Return
- `hlt` - Halt

### Planned for Future Versions

- `add`, `sub`, `mul`, `div` - Arithmetic operations
- `push`, `pop` - Stack operations
- `cmp`, `test` - Comparison operations
- `jmp`, `je`, `jne`, `jl`, `jg`, etc. - Jump instructions
- `call` - Function calls
- `inc`, `dec` - Increment/decrement

## Architecture

### Lexer (Tokenizer)
- Memparse source code menjadi tokens
- Mengenali keywords, identifiers, numbers, strings
- Handle comments dan whitespace

### Parser/Assembler
- Memproses tokens menjadi instructions
- Mengelola sections dan labels
- Generate machine code

### Code Generator
- Encode instructions ke machine code x86-64
- Generate ELF64 executables
- Handle relocations (basic)

## File Format Support

### Input Format (.asem)
- Text files dengan NASM-like syntax
- UTF-8 encoding
- Unix/Linux line endings preferred

### Output Formats
- **Object files (.o)**: Custom simple format untuk debugging
- **ELF64 executables**: Standard Linux 64-bit executables

## Limitations

### Current Limitations
- Instruction set terbatas
- Belum support addressing modes yang kompleks
- Belum ada linker - hanya single file assembly
- Error reporting bisa diperbaiki
- Belum support preprocessor directives

### Known Issues
- Label resolution untuk jumps masih basic
- Memory addressing belum lengkap
- Floating point instructions belum ada

## Development

### Project Structure
```
asem/
├── asem.py              # Main assembler
├── asem_advanced.py     # Enhanced features
├── examples/            # Example programs
├── test.sh             # Test script
├── Makefile            # Build automation
└── README.md           # Documentation
```

### Testing

```bash
# Run all tests
./test.sh

# Or using make
make test

# Test specific example
python3 asem.py examples/simple.asem -b simple -v
./simple
echo $?  # Check exit code
```

### Contributing

1. Fork the project
2. Create feature branch
3. Add tests untuk new features
4. Update documentation
5. Submit pull request

## License

MIT License - see LICENSE file for details.

## References

- [NASM Documentation](https://nasm.us/doc/)
- [x86-64 Instruction Reference](https://www.felixcloutier.com/x86/)
- [ELF Format Specification](https://refspecs.linuxfoundation.org/elf/elf.pdf)
- [Linux System Calls](https://man7.org/linux/man-pages/man2/syscalls.2.html)
