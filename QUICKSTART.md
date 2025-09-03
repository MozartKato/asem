# Quick Start Guide

Get started with ASEM Assembler in 5 minutes!

## Installation

```bash
git clone https://github.com/yourusername/asem-assembler.git
cd asem-assembler
```

No additional dependencies required! ASEM works with just Python 3.8+.

## Your First Program

Create `hello.asem`:
```assembly
section .data
    msg db 'Hello, ASEM!', 10, 0

section .text
    global _start

_start:
    move rax, 1        ; sys_write
    move rdi, 1        ; stdout
    move rsi, msg      ; message
    move rdx, 12       ; length
    syscall

    move rax, 60       ; sys_exit
    move rdi, 0        ; status
    syscall
```

## Compile and Run

```bash
# Compile to executable
python src/asem.py hello.asem -b hello

# Run it
./hello
```

Output: `Hello, ASEM!`

## Key Features Demo

### Case Insensitive
```assembly
MOVE rax, 42    ; UPPERCASE works
move rbx, 13    ; lowercase works  
MoVe rcx, 7     ; MiXeD case works
```

### Descriptive Instructions
```assembly
move rax, 10           ; instead of mov
add rax, 5             ; clear and descriptive
subtract rax, 3        ; easy to understand
increment rax          ; instead of inc
push rax               ; stack operations
pop rbx                ; more readable
```

### Full x86-64 Support
```assembly
; All register types work
move rax, rbx          ; 64-bit
move eax, ebx          ; 32-bit  
move ax, bx            ; 16-bit
move al, bl            ; 8-bit
move xmm0, xmm1        ; SSE registers
```

## More Examples

```bash
# Try the examples
python src/asem.py examples/arithmetic.asem -b arithmetic && ./arithmetic
echo "Exit code: $?"  # Shows result of calculation

python src/asem.py examples/comprehensive_example.asem -b comprehensive && ./comprehensive  
echo "Exit code: $?"  # Shows 15 (result of 10+5)
```

## What's Next?

- Check out `examples/` for more programs
- Read `docs/DOCUMENTATION.md` for full instruction set
- Run tests with `python -m pytest`
- Build your own assembly programs!

## Quick Reference

| ASEM Instruction | x86-64 Equivalent | Description |
|------------------|-------------------|-------------|
| `move` | `mov` | Move data |
| `add` | `add` | Addition |
| `subtract` | `sub` | Subtraction |
| `increment` | `inc` | Increment by 1 |
| `decrement` | `dec` | Decrement by 1 |
| `push` | `push` | Push to stack |
| `pop` | `pop` | Pop from stack |
| `compare` | `cmp` | Compare values |
| `jump_equal` | `je` | Jump if equal |
| `syscall` | `syscall` | System call |

**50+ more instructions available!** All case insensitive.

Happy assembling! 🎉
