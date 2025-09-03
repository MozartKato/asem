# ASEM Examples

This folder contains example programs that demonstrate the features of ASEM assembler.

## Basic Examples

### `hello.asem`
Simple "Hello, World!" program demonstrating:
- Basic sections (.data and .text)
- String data declaration
- System calls
- Case insensitive syntax

```bash
python ../src/asem.py hello.asem -b hello && ./hello
```

### `simple.asem`
Basic exit program showing minimal ASEM syntax:
- Simple instruction usage
- Exit system call

## Comprehensive Examples

### `comprehensive_example.asem`
Demonstrates all major features:
- Arithmetic operations (add, subtract)
- Stack operations (push, pop)
- Bitwise operations (and, or, exclusive_or)
- Case insensitive instructions
- Memory addressing
- Exit with computed result

```bash
python ../src/asem.py comprehensive_example.asem -b comprehensive && ./comprehensive
echo "Exit code: $?"  # Should show 15 (10+5)
```

### `arithmetic.asem`
Focus on arithmetic operations:
- ADD, SUB operations
- Register-to-register moves
- Mathematical calculations

### `case_insensitive_demo.asem`
Demonstrates case insensitivity:
- UPPERCASE instructions
- lowercase instructions  
- MiXeD cAsE instructions
- All work identically

## Advanced Examples

### `advanced_features_demo.asem`
Shows advanced assembly features:
- Loop constructs
- Complex arithmetic
- Stack manipulation
- Bitwise operations

### `stack_test.asem`
Demonstrates stack operations:
- PUSH and POP instructions
- Stack-based calculations
- Register preservation

## Running Examples

All examples can be run with:
```bash
# Compile to binary
python ../src/asem.py <example>.asem -b <output_name>

# Run the binary
./<output_name>

# Check exit code
echo "Exit code: $?"
```

## Expected Results

| Example | Expected Exit Code | Description |
|---------|-------------------|-------------|
| `hello.asem` | 0 | Successful program termination |
| `simple.asem` | 42 | Custom exit code |
| `comprehensive_example.asem` | 15 | Result of 10+5 arithmetic |
| `arithmetic.asem` | 28 | Complex calculation result |
| `case_insensitive_demo.asem` | 0 | Case insensitive demo |
