#!/usr/bin/env python3
"""Build the original teaching programs with a deliberately small assembler.

This accepts only the documented instruction forms used by these examples. It
is not a replacement for a general 6502 or Z80 assembler. No packages, ROMs,
operating-system files or external downloads are needed.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def expression(text: str, labels: dict[str, int], missing: bool = False) -> int:
    text = text.strip()
    low = text.startswith('<')
    high = text.startswith('>')
    if low or high:
        text = text[1:]
    text = re.sub(r'\$([0-9A-Fa-f]+)', r'0x\1', text)
    tree = ast.parse(text, mode='eval')

    def evaluate(node: ast.AST) -> int:
        if isinstance(node, ast.Expression):
            return evaluate(node.body)
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return node.value
        if isinstance(node, ast.Name):
            if node.id not in labels and not missing:
                raise ValueError(f'Unknown symbol: {node.id}')
            return labels.get(node.id, 0)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
            left, right = evaluate(node.left), evaluate(node.right)
            return left + right if isinstance(node.op, ast.Add) else left - right
        raise ValueError(f'Unsupported expression: {text}')

    value = evaluate(tree)
    return value & 255 if low else (value >> 8) & 255 if high else value


OP6502 = {
    ('CLD', ''): 0xD8, ('RTS', ''): 0x60, ('PHA', ''): 0x48,
    ('PLA', ''): 0x68, ('INX', ''): 0xE8, ('CLC', ''): 0x18,
    ('LSR', 'A'): 0x4A,
    ('LDA', '#'): 0xA9, ('LDX', '#'): 0xA2, ('LDY', '#'): 0xA0,
    ('CMP', '#'): 0xC9, ('CPX', '#'): 0xE0, ('AND', '#'): 0x29,
    ('ORA', '#'): 0x09, ('ADC', '#'): 0x69,
    ('LDA', 'zp'): 0xA5, ('STA', 'zp'): 0x85, ('ORA', 'zp'): 0x05,
    ('INC', 'zp'): 0xE6, ('DEC', 'zp'): 0xC6,
    ('LDA', 'absx'): 0xBD, ('LDA', 'indy'): 0xB1,
    ('JSR', 'abs'): 0x20, ('JMP', 'abs'): 0x4C,
    ('BEQ', 'rel'): 0xF0, ('BNE', 'rel'): 0xD0, ('BCC', 'rel'): 0x90,
}


def instruction(cpu: str, op: str, arg: str, pc: int,
                labels: dict[str, int], first: bool) -> list[int]:
    def value(s: str) -> int:
        return expression(s, labels, first)

    def word(n: int) -> list[int]:
        if not first and not 0 <= n <= 65535:
            raise ValueError('Address outside 16-bit range')
        return [n & 255, (n >> 8) & 255]

    def relative(opcode: int, destination: str) -> list[int]:
        delta = value(destination) - (pc + 2)
        if not first and not -128 <= delta <= 127:
            raise ValueError(f'Branch out of range at ${pc:04X}')
        return [opcode, delta & 255]

    if cpu == '6502':
        if not arg or arg == 'A':
            mode, operand = arg, ''
        elif op in ('BEQ', 'BNE', 'BCC'):
            return relative(OP6502[(op, 'rel')], arg)
        elif arg.startswith('#'):
            mode, operand = '#', arg[1:]
        elif arg.startswith('(') and arg.endswith('),Y'):
            mode, operand = 'indy', arg[1:-3]
        elif arg.endswith(',X'):
            mode, operand = 'absx', arg[:-2]
        elif re.fullmatch(r'\$[0-9A-Fa-f]{1,2}', arg):
            mode, operand = 'zp', arg
        else:
            mode, operand = 'abs', arg
        result = [OP6502[(op, mode)]]
        if mode in ('#', 'zp', 'indy'):
            n = value(operand)
            if not first and not 0 <= n <= 255:
                raise ValueError('Byte outside range')
            result.append(n & 255)
        elif mode in ('abs', 'absx'):
            result.extend(word(value(operand)))
        return result

    fixed = {
        ('RET', ''): [0xC9], ('RET', 'Z'): [0xC8], ('RRCA', ''): [0x0F],
        ('LD', 'A,(HL)'): [0x7E], ('LD', 'A,B'): [0x78],
        ('LD', 'A,D'): [0x7A], ('LD', 'E,A'): [0x5F],
        ('INC', 'HL'): [0x23], ('INC', 'D'): [0x14], ('DEC', 'BC'): [0x0B],
        ('OR', 'C'): [0xB1], ('OR', 'A'): [0xB7],
    }
    if (op, arg) in fixed:
        return fixed[(op, arg)]
    if op in ('PUSH', 'POP'):
        registers = {'BC': 0, 'DE': 1, 'HL': 2, 'AF': 3}
        return [(0xC5 if op == 'PUSH' else 0xC1) + 16 * registers[arg]]
    if op in ('CALL', 'JP'):
        return [0xCD if op == 'CALL' else 0xC3] + word(value(arg))
    if op == 'JR':
        bits = arg.split(',')
        cond, dest = ('', bits[0]) if len(bits) == 1 else bits
        return relative({'': 0x18, 'Z': 0x28, 'NZ': 0x20, 'C': 0x38}[cond], dest)
    if op == 'LD':
        register, operand = arg.split(',', 1)
        if register in ('BC', 'DE', 'HL', 'SP'):
            return [{'BC': 0x01, 'DE': 0x11, 'HL': 0x21, 'SP': 0x31}[register]] + word(value(operand))
        opcode = {'B': 0x06, 'C': 0x0E, 'D': 0x16, 'E': 0x1E, 'A': 0x3E}[register]
        n = value(operand)
        if not first and not 0 <= n <= 255:
            raise ValueError('Byte outside range')
        return [opcode, n & 255]
    if op in ('CP', 'AND', 'ADD'):
        operand = arg[2:] if op == 'ADD' and arg.startswith('A,') else arg
        return [{'CP': 0xFE, 'AND': 0xE6, 'ADD': 0xC6}[op], value(operand) & 255]
    raise ValueError(f'Unsupported {cpu} instruction: {op} {arg}')


def assemble(source: str, cpu: str) -> tuple[int, bytes, dict[str, int]]:
    labels: dict[str, int] = {}
    origin = 0
    result: list[int] = []
    for first in (True, False):
        pc = 0
        result = []
        for number, raw in enumerate(source.splitlines(), 1):
            line = raw.split(';', 1)[0].strip()
            if not line:
                continue
            if line.endswith(':'):
                name = line[:-1]
                if first:
                    if name in labels:
                        raise ValueError(f'Duplicate label {name}')
                    labels[name] = pc
                continue
            op, _, arg = line.partition(' ')
            arg = arg.strip().replace(' ', '')
            try:
                if op == 'ORG':
                    origin = pc = expression(arg, labels, first)
                    continue
                if op == 'DB':
                    encoded = [expression(x, labels, first) for x in arg.split(',')]
                    if any(not 0 <= x <= 255 for x in encoded):
                        raise ValueError('DB byte outside range')
                else:
                    encoded = instruction(cpu, op, arg, pc, labels, first)
                result.extend(encoded)
                pc += len(encoded)
            except (KeyError, ValueError, SyntaxError) as error:
                raise ValueError(f'Line {number}: {raw}: {error}') from error
    return origin, bytes(result), labels


PREFIX6502 = '''ORG $6000
START:
CLD
JSR SETUP
COPY:
JSR MORE
BEQ DUMP
JSR FETCH
JSR OUT
JMP COPY
DUMP:
JSR SETUP
ROW:
LDA #$44
JSR OUT
LDA #$42
JSR OUT
LDA #$20
JSR OUT
LDX #$00
BYTE:
JSR FETCH
JSR HEX
INX
JSR MORE
BEQ ENDROW
CPX #$08
BEQ ENDROW
LDA #$2C
JSR OUT
JMP BYTE
ENDROW:
LDA #$0A
JSR OUT
JSR MORE
BNE ROW
LDX #$00
TAIL:
LDA SUFFIX,X
BEQ DONE
JSR OUT
INX
BNE TAIL
DONE:
RTS
SETUP:
LDA #<TEXT
STA $06
LDA #>TEXT
STA $07
LDA #<(FINISH-TEXT)
STA $08
LDA #>(FINISH-TEXT)
STA $09
RTS
MORE:
LDA $08
ORA $09
RTS
FETCH:
LDY #$00
LDA ($06),Y
INC $06
BNE GOT
INC $07
GOT:
PHA
LDA $08
BNE LOWER
DEC $09
LOWER:
DEC $08
PLA
RTS
HEX:
PHA
LDA #$24
JSR OUT
PLA
PHA
LSR A
LSR A
LSR A
LSR A
JSR NIBBLE
PLA
AND #$0F
NIBBLE:
CMP #$0A
BCC DIGIT
CLC
ADC #$07
DIGIT:
CLC
ADC #$30
OUT:
CMP #$0A
BNE NORMAL
LDA #$0D
NORMAL:
ORA #$80
JSR $FDF0
RTS
SUFFIX:
DB $46,$49,$4E,$49,$53,$48,$3A,$0A,$00
TEXT:
'''

PREFIXZ80 = '''ORG $0100
START:
LD HL,TEXT
LD BC,FINISH-TEXT
COPY:
LD A,B
OR C
JR Z,DUMP
LD A,(HL)
INC HL
DEC BC
CALL OUT
JR COPY
DUMP:
LD HL,TEXT
LD BC,FINISH-TEXT
ROW:
LD A,$44
CALL OUT
LD A,$42
CALL OUT
LD A,$20
CALL OUT
LD D,$00
BYTE:
LD A,(HL)
INC HL
DEC BC
CALL HEX
INC D
LD A,B
OR C
JR Z,ENDROW
LD A,D
CP $08
JR Z,ENDROW
LD A,$2C
CALL OUT
JR BYTE
ENDROW:
LD A,$0A
CALL OUT
LD A,B
OR C
JR NZ,ROW
LD HL,SUFFIX
TAIL:
LD A,(HL)
OR A
RET Z
INC HL
CALL OUT
JR TAIL
HEX:
PUSH AF
LD A,$24
CALL OUT
POP AF
PUSH AF
RRCA
RRCA
RRCA
RRCA
AND $0F
CALL NIBBLE
POP AF
AND $0F
NIBBLE:
CP $0A
JR C,DIGIT
ADD A,$07
DIGIT:
ADD A,$30
JP OUT
OUT:
PUSH AF
PUSH BC
PUSH DE
PUSH HL
CP $0A
JR NZ,CHAR
LD E,$0D
LD C,$02
CALL $0005
LD E,$0A
JR SEND
CHAR:
LD E,A
SEND:
LD C,$02
CALL $0005
POP HL
POP DE
POP BC
POP AF
RET
SUFFIX:
DB $46,$49,$4E,$49,$53,$48,$3A,$0A,$00
TEXT:
'''


def quine_source(prefix: str) -> str:
    data = prefix.encode('ascii')
    declarations = ''.join('DB ' + ','.join(f'${n:02X}' for n in data[i:i+8]) + '\n'
                           for i in range(0, len(data), 8))
    return prefix + declarations + 'FINISH:\n'


# Apple Microsoft CP/M 2.2, 35 tracks, 32 logical 128-byte records/track,
# 3 reserved tracks, 1K allocation blocks, 64 directory entries. This is an
# original *data* disk, containing no boot loader, BIOS, BDOS, ROM or vendor code.
CPM_PHYSICAL = [0, 3, 6, 9, 12, 15, 2, 5, 8, 11, 14, 1, 4, 7, 10, 13]
PRODOS_PHYSICAL_TO_FILE = [0, 8, 1, 9, 2, 10, 3, 11, 4, 12, 5, 13, 6, 14, 7, 15]


def cpm_data_disk(files: dict[str, bytes]) -> bytes:
    logical = bytearray(b'\xE5' * (32 * 4096))
    block = 2
    entry = 0
    for name, original in files.items():
        stem, suffix = name.split('.')
        if not re.fullmatch('[A-Z0-9_]{1,8}', stem) or not re.fullmatch('[A-Z0-9]{1,3}', suffix):
            raise ValueError(f'Not an 8.3 CP/M name: {name}')
        records = (len(original) + 127) // 128
        padded = original.ljust(records * 128, b'\x1A')
        for extent, start in enumerate(range(0, records, 128)):
            count = min(128, records - start)
            blocks = (count + 7) // 8
            if block + blocks > 128 or entry >= 64:
                raise ValueError('Teaching disk is full')
            record = bytearray(32)
            record[1:12] = (stem.ljust(8) + suffix.ljust(3)).encode('ascii')
            record[12], record[15] = extent, count
            record[16:16+blocks] = bytes(range(block, block+blocks))
            logical[entry*32:(entry+1)*32] = record
            content = padded[start*128:(start+count)*128]
            logical[block*1024:block*1024+len(content)] = content
            block += blocks
            entry += 1
    disk = bytearray(35*4096)
    for sector in range(32*16):
        track, index = divmod(sector, 16)
        file_sector = PRODOS_PHYSICAL_TO_FILE[CPM_PHYSICAL[index]]
        offset = (track+3)*4096 + file_sector*256
        disk[offset:offset+256] = logical[sector*256:(sector+1)*256]
    return bytes(disk)


def build() -> dict:
    report = {}
    for cpu, prefix in [('6502', PREFIX6502), ('z80', PREFIXZ80)]:
        directory = ROOT / cpu
        directory.mkdir(exist_ok=True)
        source = quine_source(prefix)
        origin, binary, labels = assemble(source, cpu)
        (directory / 'quine.asm').write_text(source, encoding='ascii', newline='')
        extension = 'bin' if cpu == '6502' else 'com'
        (directory / ('quine.' + extension)).write_bytes(binary)
        report[cpu] = {'origin': origin, 'bytes': len(binary), 'sourceBytes': len(source), 'labels': labels}
        if cpu == '6502':
            monitor = '\n'.join(f'{origin+i:04X}:' + ' '.join(f'{n:02X}' for n in binary[i:i+16])
                                for i in range(0, len(binary), 16))
            monitor += f'\n{origin:04X}G\n'
            (directory / 'quine-monitor.txt').write_text(monitor, encoding='ascii', newline='')
    hello = bytes.fromhex('0E 09 11 09 01 CD 05 00 C9 48 45 4C 4C 4F 0D 0A 24')
    (ROOT / 'z80/hello.com').write_bytes(hello)
    z80_source = (ROOT / 'z80/quine.asm').read_text(encoding='ascii').replace('\n', '\r\n').encode('ascii') + b'\x1A'
    disk = cpm_data_disk({'HELLO.COM': hello, 'QUINE.COM': (ROOT / 'z80/quine.com').read_bytes(),
                          'QUINE.ASM': z80_source})
    (ROOT.parent / 'Teaching-CPM.po').write_bytes(disk)
    (ROOT / 'build-info.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    result = build()
    for name, values in result.items():
        print(f'{name}: {values["bytes"]} machine-code bytes, {values["sourceBytes"]} source bytes')
    print('Built original nonbootable Teaching-CPM.po; boot your own SoftCard CP/M disk in drive 1.')
