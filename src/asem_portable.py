#!/usr/bin/env python3
"""
Portable ASEM Assembler Entry Point
This script ensures the assembler works across different platforms
"""

import sys
import os
import platform
from pathlib import Path

def get_resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)

def ensure_examples():
    """Ensure examples directory exists and is accessible"""
    examples_dir = get_resource_path('examples')
    if not os.path.exists(examples_dir):
        # Create examples if they don't exist
        os.makedirs(examples_dir, exist_ok=True)
        
        # Create a basic example
        hello_content = '''section .data
    msg db 'Hello from ASEM!', 10, 0

section .text
    global _start

_start:
    mov rax, 1      ; sys_write
    mov rdi, 1      ; stdout  
    mov rsi, msg    ; message
    mov rdx, 17     ; length
    syscall
    
    mov rax, 60     ; sys_exit
    mov rdi, 0      ; exit status
    syscall'''
        
        with open(os.path.join(examples_dir, 'hello.asem'), 'w') as f:
            f.write(hello_content)

def main():
    """Main entry point"""
    # Ensure examples exist
    ensure_examples()
    
    # Import and run the main assembler
    try:
        # Add current directory to path for imports
        sys.path.insert(0, get_resource_path('.'))
        
        # Import the main assembler module
        from asem import main as asem_main
        
        # Run the assembler
        asem_main()
        
    except ImportError as e:
        print(f"Error importing assembler: {e}")
        print("Make sure asem.py is in the same directory")
        sys.exit(1)
    except Exception as e:
        print(f"Error running assembler: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
