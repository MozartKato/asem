# Changelog

All notable changes to the ASEM Assembler project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2025-09-03

### 🎉 Major Release - Complete Educational Assembler

#### Added
- **Comprehensive Instruction Set**: 50+ descriptive instructions
  - Arithmetic: add, subtract, multiply, divide, increment, decrement
  - Bitwise: and, or, exclusive_or, not, shift operations  
  - Stack: push, pop, push_all, pop_all
  - Control Flow: all jump variants, call, return, loops
  - System: syscall, interrupt, halt, flag operations
- **Full x86-64 Register Support**:
  - 64-bit: rax, rbx, rcx, rdx, rsi, rdi, rsp, rbp, r8-r15
  - 32-bit: eax, ebx, ecx, edx, esi, edi, esp, ebp, r8d-r15d
  - 16-bit: ax, bx, cx, dx, si, di, sp, bp, r8w-r15w
  - 8-bit: al, ah, bl, bh, cl, ch, dl, dh, sil, dil, spl, bpl, r8b-r15b
  - SSE/AVX: xmm0-xmm15, ymm0-ymm15
  - Legacy: mm0-mm7 (MMX), st0-st7 (FPU)
- **Advanced Assembly Features**:
  - Memory addressing with [register] and [label] syntax
  - 30+ assembly directives
  - Multiple data types: db, dw, dd, dq
  - Professional ELF executable generation
- **Case Insensitive Support**: All keywords work in any case combination
- **Enhanced Error Handling**: Better error reporting and debugging
- **Professional Project Structure**: GitHub-ready with CI/CD, docs, tests

#### Changed
- **Upgraded from simple to comprehensive assembler**
- **Improved instruction encoding**: Proper x86-64 machine code generation
- **Enhanced tokenizer**: Better parsing with bracket support for memory addressing
- **Expanded test suite**: 14 comprehensive unit tests

#### Fixed
- **Infinite loop bug**: Fixed token processing loops in directive handling
- **Push/Pop conflict**: Removed from directives, properly classified as instructions
- **Memory addressing**: Added support for [register] syntax in tokenizer
- **Case sensitivity**: Complete case insensitive implementation across all components

#### Verified Working
- ✅ Hello World output and clean exit (code 0)
- ✅ Arithmetic operations: 10+5=15 (verified with exit code 15)
- ✅ Complex math: 10+5-3+1-1&15|16=28 (verified with exit code 28)  
- ✅ Stack operations: push/pop working correctly
- ✅ Bitwise operations: AND, OR, XOR functional
- ✅ Case insensitivity: UPPER/lower/MiXeD all functional
- ✅ All 14 unit tests passing

## [1.0.0] - 2025-09-02

### Initial Release

#### Added
- Basic lexer and tokenizer for .asem files
- Simple instruction set with descriptive names
- Basic section support (.data, .text)
- Object file and simple binary output
- Initial case insensitive implementation
- Basic test suite
- Project documentation and structure

#### Features
- Descriptive instruction names (move, increment, decrement)
- Simple x86-64 instruction encoding
- Basic data declarations (db, dd)
- Label support
- NASM-like syntax foundation

---

## Release Summary

**v2.0.0** represents a complete transformation from a simple educational tool to a comprehensive assembler suitable for learning x86-64 assembly programming. The assembler now supports a full range of instructions, registers, and assembly features while maintaining its educational focus through descriptive syntax and case insensitivity.
