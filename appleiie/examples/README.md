# Original assembly examples

These programs and the small assembler are original project code, covered by
the project's MIT license. They need no third-party assembler, Python package,
operating-system file, ROM, or network download to build:

```bash
python3 examples/build_examples.py
```

The helper regenerates the two assembly quines, binaries, monitor text,
`build-info.json`, and the project-root `Teaching-CPM.po` data disk. The tiny
assembler intentionally supports only instruction forms used in these examples.
Its dialect uses `ORG $hhhh`, labels on separate lines ending in `:`, hexadecimal
`DB $xx,...`, and 6502 immediate low/high-byte expressions `#<LABEL`/`#>LABEL`.
It is not a general assembler and does not promise M80 or S-C source compatibility.

## Run the 6502 quine

1. Boot your clean Apple DOS 3.3 disk in Drive 1 and reach the Applesoft `]` prompt.
2. Save any existing BASIC program. The quine will use memory at `$6000`, which
   can otherwise contain BASIC program/variable data. Enter `NEW`.
3. Enter `CALL -151` to reach the `*` monitor.
4. Enter or paste the lines in `6502/quine-monitor.txt` in order. Each address/data
   line is one logical line even if the screen wraps. Its last line, `6000G`,
   runs the quine.
5. The source scrolls past, ending in `FINISH:` and a new `*` prompt. The complete
   source is in `6502/quine.asm`; the binary is `6502/quine.bin`.

To save the 1,046-byte program on your writable DOS disk, return to DOS and use:

```text
3D0G
BSAVE QUINE6502,A$6000,L$416
BRUN QUINE6502
```

The program uses zero-page bytes `$06`–`$09` as scratch, clears decimal mode,
and calls original Apple ROM screen output at `$FDF0`. It assumes ordinary
ROM output and a readable text display. It is not designed to preserve a
previous BASIC computation's scratch state.

## Run the Z80 examples

`Teaching-CPM.po` is an original **nonbootable data disk**. It contains only our
HELLO.COM, QUINE.COM, QUINE.ASM, and filesystem metadata. No vendor boot loader,
BIOS, BDOS, CP/M utility or ROM is included.

Its format is the Microsoft Apple SoftCard CP/M 2.2 Disk II layout: 35 tracks,
32 128-byte logical records per track, 3 reserved tracks, 1K allocation blocks,
64 directory entries, CP/M interleave, and **ProDOS sector ordering** in the
`.po` container. It was tested with Microsoft Apple CP/M **2.20B**, using the
current original-IIe, slot-4 SoftCard, and slot-6 Disk II implementation.
It is not a PCPI StarCard/Appli-Card or arbitrary other-machine CP/M disk.

1. Boot your own compatible Microsoft SoftCard CP/M system disk in Drive 1.
2. Put `Teaching-CPM.po` in Drive 2. B: must map to slot 6, drive 2 in that
   CP/M configuration.
3. At `A>`, enter:

```text
DIR B:
B:HELLO
B:QUINE
TYPE B:QUINE.ASM
```

HELLO prints HELLO and returns. QUINE prints all of its assembly source and
returns to the command prompt. TYPE shows a separately stored source file for
comparison: the quine does not open or depend on that file. On a pause-capable
console, Ctrl-S pauses output and another key resumes.

`z80/hello.com` is the 17-byte example in the notes. `z80/quine.com` is 992 bytes
loaded at `0100H`. Its output routine uses real CP/M BDOS function 2 through
`CALL 0005H`; it saves registers across that call. It emits CR/LF console lines
from LF source lines. Standard CP/M ASM/DDT speak Intel 8080 mnemonics; their
presence is not needed for these already assembled programs and is not assumed.

## How these quines work

Each source file has three parts: a prefix containing instructions, labels,
and fixed suffix data; `DB` declarations representing the bytes of that prefix;
and the final `FINISH:` label. The program prints the prefix, formats each
prefix byte back into a hexadecimal `DB` source declaration, and prints the
last label. Its stored data is a representation of source, not a dump of the
machine-code instructions currently being executed.

There is no source-file read, assembler-listing request, monitor disassembly,
or source text supplied as input. Native execution reproduced all 4,675 source
bytes for the 6502 and all 4,508 for the Z80, after the explicit console newline
normalization. The Z80 test loaded both programs through actual CP/M from the
new second-drive disk; output passed through CP/M BDOS. The 6502 test used the
original 1983 Apple IIe ROM's screen-output routine.

To experiment, change `PREFIX6502` or `PREFIXZ80` in `build_examples.py`, then
rebuild. This regenerates both the source's quoted representation and the
executable. If you edit only a generated `.asm` instruction or only its quoted
`DB` representation, output no longer matches the changed source. These are
self-contained examples rather than size competitions; printing complete
source in assembly takes substantially more machinery than the BASIC quines.
