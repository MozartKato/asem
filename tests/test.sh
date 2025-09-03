#!/bin/bash

# Test script for ASEM assembler

echo "=== ASEM Assembler Test Script ==="
echo

# Make asem.py executable
chmod +x asem.py

# Test counter
TESTS_PASSED=0
TESTS_FAILED=0

# Function to run test
run_test() {
    local test_name="$1"
    local source_file="$2"
    local expected_exit_code="$3"
    
    echo "Testing: $test_name"
    
    # Compile to binary
    if python3 asem.py "$source_file" -b "test_$test_name" -v > /dev/null 2>&1; then
        echo "  ✓ Compilation successful"
        
        # Run the binary and check exit code
        ./test_$test_name > /dev/null 2>&1
        actual_exit_code=$?
        
        if [ "$actual_exit_code" -eq "$expected_exit_code" ]; then
            echo "  ✓ Exit code correct ($expected_exit_code)"
            TESTS_PASSED=$((TESTS_PASSED + 1))
        else
            echo "  ✗ Exit code wrong (expected $expected_exit_code, got $actual_exit_code)"
            TESTS_FAILED=$((TESTS_FAILED + 1))
        fi
    else
        echo "  ✗ Compilation failed"
        TESTS_FAILED=$((TESTS_FAILED + 1))
    fi
    
    # Cleanup
    rm -f "test_$test_name"
    echo
}

echo "Running test cases..."
echo

# Test 1: Simple exit
run_test "simple" "examples/simple.asem" 42

# Test 2: Hello world (should exit with 0)
run_test "hello" "examples/hello.asem" 0

# Test 3: Demo program
run_test "demo" "examples/demo.asem" 0

# Test 4: Arithmetic example
run_test "arithmetic" "examples/arithmetic.asem" 0

echo "=== Test Results ==="
echo "Tests passed: $TESTS_PASSED"
echo "Tests failed: $TESTS_FAILED"
echo "Total tests:  $((TESTS_PASSED + TESTS_FAILED))"

if [ $TESTS_FAILED -eq 0 ]; then
    echo "🎉 All tests passed!"
    exit 0
else
    echo "❌ Some tests failed"
    exit 1
fi
