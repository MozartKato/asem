# ASEM Assembler

A comprehensive educational assembler for .asem files that translates descriptive assembly syntax into x86-64 machine code.

## What is ASEM?

ASEM is an **educational assembler** designed to make assembly language more readable by using descriptive instruction names instead of cryptic abbreviations:

- `move` instead of `mov`
- `increment` instead of `inc`
- `decrement` instead of `dec`
- `add` instead of `add`
- `subtract` instead of `sub`
- `push` instead of `push`
- `pop` instead of `pop`
- And 50+ more descriptive instructions...

**Note**: While comprehensive for educational purposes, this assembler is designed for learning x86-64 assembly programming.

## Features

- ✅ **Descriptive Syntax**: More readable instruction names
- ✅ **Extended Instruction Set**: 50+ descriptive instructions  
- ✅ **Complete Register Support**: All x86-64 registers (GPR, SSE, AVX, FPU)
- ✅ **Arithmetic Operations**: add, subtract, multiply, divide, increment, decrement
- ✅ **Bitwise Operations**: and, or, exclusive_or, not, shift operations
- ✅ **Stack Operations**: push, pop, push_all, pop_all
- ✅ **Control Flow**: jump variants, call, return, loop operations
- ✅ **Comparison**: compare, test, string operations
- ✅ **System Instructions**: syscall, interrupt, flag operations
- ✅ **Case Insensitive**: UPPER, lower, MiXeD case all work
- ✅ **Multiple Data Types**: db, dw, dd, dq, and more
- ✅ **Advanced Directives**: 30+ assembly directives
- ✅ **Output Formats**: Object files (.o) and binary executables

## Quick Examples

### Basic Hello World (Case Insensitive)
```assembly
; hello.asem - A simple Hello World (Case insensitive!)
SECTION .data
    msg DB 'Hello, World!', 10, 0

Section .Text
    GLOBAL _start

_start:
    MOVE rax, 1          ; sys_write (any case works!)
    move rdi, 1          ; stdout  
    Move rsi, msg        ; message
    MOVE rdx, 13         ; length
    SYSCALL
    
    move rax, 60         ; sys_exit
    move rdi, 0          ; status
    syscall
```

### Comprehensive Example - All Features
```assembly
; comprehensive.asem - Demonstrate all capabilities
section .data
    number1 dd 10
    number2 dd 5
    result dd 0

section .text
    global _start

_start:
    ; Arithmetic operations (case insensitive demo)
    MOVE rax, [number1]    ; Load first number (UPPERCASE)
    move rbx, [number2]    ; Load second number (lowercase)  
    Add rax, rbx           ; Add them (Mixed case)
    MOVE [result], rax     ; Store result

    ; Stack operations
    push rax               ; Save result on stack
    increment rax          ; Modify in register
    decrement rax          ; Back to original
    pop rbx                ; Get from stack, should equal rax

    ; Bitwise operations
    and rax, 0xFF          ; Keep only lower 8 bits
    or rax, 0x100          ; Set bit 8
    exclusive_or rbx, rbx  ; Clear rbx

    ; System call to exit with our result
    move rax, 60           ; sys_exit
    move rdi, 15           ; Should exit with code 15 (10+5)
    syscall
```

## Supported Instructions (50+)

### Data Movement
- `move` → mov (register/memory/immediate)
- `load_effective_address` → lea 
- `exchange` → xchg

### Arithmetic Operations
- `add` → add (addition)
- `subtract` → sub (subtraction) 
- `multiply` → mul (unsigned multiply)
- `signed_multiply` → imul (signed multiply)
- `divide` → div (unsigned divide)
- `signed_divide` → idiv (signed divide)
- `increment` → inc
- `decrement` → dec
- `negate` → neg
- `absolute` → (custom implementation)

### Bitwise Operations
- `and` → and (bitwise AND)
- `or` → or (bitwise OR) 
- `exclusive_or` → xor (XOR)
- `not` → not (bitwise NOT)
- `shift_left` → shl
- `shift_right` → shr
- `arithmetic_shift_right` → sar
- `rotate_left` → rol
- `rotate_right` → ror

### Stack Operations
- `push` → push (push to stack)
- `pop` → pop (pop from stack)
- `push_all` → pusha (push all registers)
- `pop_all` → popa (pop all registers)

### Control Flow
- `jump` → jmp (unconditional jump)
- `jump_equal` → je (jump if equal)
- `jump_not_equal` → jne
- `jump_less` → jl (jump if less)
- `jump_less_equal` → jle
- `jump_greater` → jg (jump if greater)
- `jump_greater_equal` → jge
- `jump_carry` → jc
- `jump_not_carry` → jnc
- `jump_overflow` → jo
- `jump_not_overflow` → jno
- `call` → call (function call)
- `return` → ret (function return)
- `loop` → loop
- `loop_equal` → loope
- `loop_not_equal` → loopne

### Comparison & Testing
- `compare` → cmp (compare values)
- `test` → test (bitwise test)

### String Operations
- `move_string` → movs (move string)
- `compare_string` → cmps (compare strings)
- `scan_string` → scas (scan string)
- `store_string` → stos (store string)
- `load_string` → lods (load string)

### System & Control
- `syscall` → syscall (system call)
- `interrupt` → int (software interrupt)
- `halt` → hlt (halt processor)
- `no_operation` → nop (no operation)
- `clear_carry` → clc (clear carry flag)
- `set_carry` → stc (set carry flag)
- `clear_direction` → cld (clear direction flag)
- `set_direction` → std (set direction flag)

All instructions are **case insensitive** - use UPPER, lower, or MiXeD case!

## Installation & Usage

### From Source
```bash
git clone https://github.com/yourusername/asem-assembler.git
cd asem-assembler
```

### Using the Assembler
```bash
# Compile to object file
python src/asem.py program.asem -o program.o

# Compile to executable binary  
python src/asem.py program.asem -b program

# Run the executable
./program
echo "Exit code: $?"
```

### Examples
```bash
cd examples/
python ../src/asem.py hello.asem -b hello && ./hello
python ../src/asem.py comprehensive_example.asem -b comprehensive && ./comprehensive
python ../src/asem.py arithmetic_test.asem -b arithmetic && ./arithmetic
```

### From Source
```bash
git clone https://github.com/yourusername/asem-assembler.git
cd asem-assembler
python src/asem.py examples/hello.asem -o hello
./hello  # On Linux
```

### Using Python Package
```bash
pip install -e .
asem examples/hello.asem -o hello
```

## Supported Instructions

Currently supports these descriptive instructions:

| ASEM Instruction | Traditional | Description |
|------------------|-------------|-------------|
| `move`           | `mov`       | Move data between registers/memory |
| `increment`      | `inc`       | Increment value by 1 |
| `decrement`      | `dec`       | Decrement value by 1 |
| `return`         | `ret`       | Return from function |
| `jump`           | `jmp`       | Unconditional jump |
| `interrupt`      | `int`       | Software interrupt |
| `no_operation`   | `nop`       | No operation |
| `halt`           | `hlt`       | Halt processor |
| `syscall`        | `syscall`   | System call (unchanged) |
| `add`            | `add`       | Addition (unchanged) |

## Examples

Check the `examples/` directory for sample programs:
- `hello.asem` - Hello World program
- `simple.asem` - Simple exit program  
- `demo.asem` - Feature demonstration

## Limitations

This is a **simple educational assembler** with limitations:
- Only basic x86-64 instructions supported
- Limited addressing modes
- No complex macro support
- No optimizations
- Basic error reporting

## Development

```bash
# Run tests
python -m pytest tests/ -v

# Build binary
python scripts/build.py

# Clean build files
make clean
```

## Contributing

This is a simple educational project. Contributions are welcome:

1. Fork the repository
2. Create a feature branch  
3. Add tests if needed
4. Submit a pull request

## License

MIT License - see [LICENSE](LICENSE) file for details.

---

**Note**: This is an educational assembler project, not intended for production use. It's designed to help learn assembly concepts with more readable instruction names.

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by [NASM](https://nasm.us/) syntax
- Built for educational purposes
- Part of assembly language learning project
