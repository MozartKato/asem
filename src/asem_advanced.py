#!/usr/bin/env python3

"""
ASEM - Advanced Assembler Extensions
Additional utilities and improved instruction support
"""

import struct
from typing import Dict, List

class AdvancedInstructionEncoder:
    """Enhanced instruction encoder with more x86-64 instructions"""
    
    def __init__(self):
        self.register_codes = {
            # 64-bit registers
            'rax': 0, 'rcx': 1, 'rdx': 2, 'rbx': 3,
            'rsp': 4, 'rbp': 5, 'rsi': 6, 'rdi': 7,
            'r8': 8, 'r9': 9, 'r10': 10, 'r11': 11,
            'r12': 12, 'r13': 13, 'r14': 14, 'r15': 15,
            # 32-bit registers  
            'eax': 0, 'ecx': 1, 'edx': 2, 'ebx': 3,
            'esp': 4, 'ebp': 5, 'esi': 6, 'edi': 7,
        }
    
    def encode_add(self, operands: List[str]) -> bytes:
        """Encode ADD instruction"""
        if len(operands) != 2:
            return b'\x90'  # NOP fallback
        
        dst, src = operands
        
        # add rax, immediate
        if dst == 'rax' and src.isdigit():
            value = int(src)
            if value <= 127 and value >= -128:
                return b'\x48\x83\xc0' + struct.pack('b', value)
            else:
                return b'\x48\x05' + struct.pack('<I', value & 0xffffffff)
        
        return b'\x90'  # NOP fallback
    
    def encode_sub(self, operands: List[str]) -> bytes:
        """Encode SUB instruction"""  
        if len(operands) != 2:
            return b'\x90'
        
        dst, src = operands
        
        # sub rax, immediate
        if dst == 'rax' and src.isdigit():
            value = int(src)
            if value <= 127 and value >= -128:
                return b'\x48\x83\xe8' + struct.pack('b', value)
            else:
                return b'\x48\x2d' + struct.pack('<I', value & 0xffffffff)
        
        return b'\x90'
    
    def encode_push(self, operands: List[str]) -> bytes:
        """Encode PUSH instruction"""
        if len(operands) != 1:
            return b'\x90'
        
        operand = operands[0]
        
        if operand in self.register_codes:
            reg_code = self.register_codes[operand]
            if operand.startswith('r') and len(operand) > 1:  # 64-bit register
                if reg_code >= 8:
                    return b'\x41' + struct.pack('B', 0x50 + (reg_code - 8))
                else:
                    return struct.pack('B', 0x50 + reg_code)
        
        return b'\x90'
    
    def encode_pop(self, operands: List[str]) -> bytes:
        """Encode POP instruction"""
        if len(operands) != 1:
            return b'\x90'
        
        operand = operands[0]
        
        if operand in self.register_codes:
            reg_code = self.register_codes[operand]
            if operand.startswith('r') and len(operand) > 1:  # 64-bit register
                if reg_code >= 8:
                    return b'\x41' + struct.pack('B', 0x58 + (reg_code - 8))
                else:
                    return struct.pack('B', 0x58 + reg_code)
        
        return b'\x90'
    
    def encode_cmp(self, operands: List[str]) -> bytes:
        """Encode CMP instruction"""
        if len(operands) != 2:
            return b'\x90'
        
        dst, src = operands
        
        # cmp rax, immediate
        if dst == 'rax' and src.isdigit():
            value = int(src)
            return b'\x48\x3d' + struct.pack('<I', value & 0xffffffff)
        
        return b'\x90'
    
    def encode_jmp(self, operands: List[str]) -> bytes:
        """Encode JMP instruction - simplified"""
        if len(operands) != 1:
            return b'\x90'
        
        # For now, just return a short jump with placeholder offset
        return b'\xeb\x00'  # jmp +0 (will need relocation)
    
    def encode_je(self, operands: List[str]) -> bytes:
        """Encode JE instruction"""
        if len(operands) != 1:
            return b'\x90'
        
        return b'\x74\x00'  # je +0 (will need relocation)
    
    def encode_jne(self, operands: List[str]) -> bytes:
        """Encode JNE instruction"""
        if len(operands) != 1:
            return b'\x90'
        
        return b'\x75\x00'  # jne +0 (will need relocation)

class ELFGenerator:
    """Improved ELF file generator"""
    
    def __init__(self):
        self.base_address = 0x400000
        self.entry_offset = 0x78  # Standard entry point offset
    
    def generate_elf64(self, code: bytes, output_path: str):
        """Generate a proper ELF64 executable"""
        
        # ELF Header (64 bytes)
        elf_header = bytearray(64)
        
        # ELF Magic + Class + Data + Version + ABI
        elf_header[0:16] = b'\x7fELF\x02\x01\x01\x00' + b'\x00' * 8
        
        # e_type (executable)
        elf_header[16:18] = struct.pack('<H', 2)
        
        # e_machine (x86-64)
        elf_header[18:20] = struct.pack('<H', 0x3e)
        
        # e_version
        elf_header[20:24] = struct.pack('<I', 1)
        
        # e_entry (entry point)
        elf_header[24:32] = struct.pack('<Q', self.base_address + self.entry_offset)
        
        # e_phoff (program header offset)
        elf_header[32:40] = struct.pack('<Q', 64)
        
        # e_shoff (section header offset - 0 for now)
        elf_header[40:48] = struct.pack('<Q', 0)
        
        # e_flags
        elf_header[48:52] = struct.pack('<I', 0)
        
        # e_ehsize (ELF header size)
        elf_header[52:54] = struct.pack('<H', 64)
        
        # e_phentsize (program header entry size)
        elf_header[54:56] = struct.pack('<H', 56)
        
        # e_phnum (number of program header entries)
        elf_header[56:58] = struct.pack('<H', 1)
        
        # e_shentsize (section header entry size)
        elf_header[58:60] = struct.pack('<H', 64)
        
        # e_shnum (number of section header entries)
        elf_header[60:62] = struct.pack('<H', 0)
        
        # e_shstrndx (section header string table index)
        elf_header[62:64] = struct.pack('<H', 0)
        
        # Program Header (56 bytes)
        prog_header = bytearray(56)
        
        # p_type (PT_LOAD)
        prog_header[0:4] = struct.pack('<I', 1)
        
        # p_flags (PF_X | PF_R = executable + readable)
        prog_header[4:8] = struct.pack('<I', 5)
        
        # p_offset (offset in file)
        prog_header[8:16] = struct.pack('<Q', 0)
        
        # p_vaddr (virtual address)
        prog_header[16:24] = struct.pack('<Q', self.base_address)
        
        # p_paddr (physical address)
        prog_header[24:32] = struct.pack('<Q', self.base_address)
        
        # p_filesz (size in file)
        file_size = 64 + 56 + len(code)  # ELF header + Program header + code
        prog_header[32:40] = struct.pack('<Q', file_size)
        
        # p_memsz (size in memory)
        prog_header[40:48] = struct.pack('<Q', file_size)
        
        # p_align (alignment)
        prog_header[48:56] = struct.pack('<Q', 0x1000)
        
        # Write ELF file
        with open(output_path, 'wb') as f:
            f.write(elf_header)
            f.write(prog_header)
            f.write(code)
        
        # Make executable
        import os
        os.chmod(output_path, 0o755)

def create_enhanced_assembler():
    """Create an enhanced version of the assembler with more instructions"""
    
    from asem import Assembler
    
    class EnhancedAssembler(Assembler):
        def __init__(self):
            super().__init__()
            
            # Add enhanced instruction encodings
            encoder = AdvancedInstructionEncoder()
            
            self.instruction_encodings.update({
                'add': encoder.encode_add,
                'sub': encoder.encode_sub,
                'push': encoder.encode_push,
                'pop': encoder.encode_pop,
                'cmp': encoder.encode_cmp,
                'jmp': encoder.encode_jmp,
                'je': encoder.encode_je,
                'jne': encoder.encode_jne,
                'inc': lambda ops: b'\x48\xff\xc0' if ops and ops[0] == 'rax' else b'\x90',
                'dec': lambda ops: b'\x48\xff\xc8' if ops and ops[0] == 'rax' else b'\x90',
            })
        
        def generate_elf_binary(self, output_path: str):
            """Use enhanced ELF generator"""
            
            # Find .text section
            text_section = self.sections.get('.text')
            if not text_section:
                raise RuntimeError("No .text section found")
            
            # Combine instruction machine code
            code = b''
            for inst in text_section.instructions:
                code += inst.machine_code
            
            if not code:
                code = b'\x90'  # At least one NOP
            
            # Use enhanced ELF generator
            elf_gen = ELFGenerator()
            elf_gen.generate_elf64(code, output_path)
    
    return EnhancedAssembler
