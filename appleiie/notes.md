
> *“Hacking is the art of esoteric quests, of priceless and worthless secrets.
> Odd bits of raw data from smashed machinery of intelligence and slavery
> reassembled in a mosaic both hilarious in its absurdity and frightening in its power.”*
>
> — **Dr. Who**, [*Phrack*, Issue 43](https://phrack.org/issues/43/phrack-pro-phile-on-doctor-who)

# Odd bits of raw data

A companion for the Apple //e workbench: BASIC, CP/M, assembly, and historical cybersecurity artifacts. Edit **notes.md** to make this your own. Publishing offers to keep or merge existing deployed notes, preserving your additions.

## Getting started

Put a boot disk in Drive 1 and power on, or use **Ctrl–Open Apple–Reset**. A powered Apple waiting for a disk can boot as soon as one is inserted. Insertion itself does not press Reset. Use Drive 2 for a data disk or another experimental copy.

Tap the screen to type with your mobile keyboard. For special chords, click Ctrl, Shift, or an Apple key to latch it, then click the other key. Click the modifier again to release it. **Ctrl–Reset** keeps RAM; switching power off and on starts fresh RAM. Both retain the working disks.

| Prompt | Environment | Try |
| --- | --- | --- |
| `]` | Applesoft BASIC; usually with DOS after a DOS disk boots | `PRINT 2+2`, `LIST`, `CATALOG` |
| `>` | Often Integer BASIC; identify the disk/dialect first | Use an Applesoft DOS disk for the examples below |
| `*` | Apple machine-language monitor | `300.314` examines memory; `3D0G` returns to resident DOS 3.3 |
| `A>` | CP/M on the Z80 SoftCard | `DIR`, `TYPE filename`, `B:` |

This is an original **1983 IIe with an NMOS 6502**, plus a Microsoft Z80 SoftCard in slot 4. It is not an enhanced 65C02 IIe, IIgs, or PCPI StarCard. A `.dsk` suffix does not identify the operating system. `.do` usually denotes DOS sector order; `.po` denotes ProDOS sector order even when the filesystem inside is CP/M. Rename images only when their ordering is known.

Disk changes belong to this browser session. A drive's **Download copy** control saves its current working image to your computer without changing the website's original. Keep a clean master and a separate writable experimental copy.

## Applesoft BASIC

### A short primer

Boot an Applesoft Apple DOS 3.3 disk and reach `]`. Unnumbered commands run immediately; numbered lines become the program in RAM. `NEW` clears that program.

```basic
NEW
10 INPUT "YOUR SISTER'S NAME";N$
20 FOR I=1 TO 50
30 PRINT N$;" IS A BUTTHEAD"
40 NEXT I
50 END
RUN
```

`N$` is a string; `I` is numeric. `FOR`/`NEXT` print the line 50 times. A semicolon joins output pieces; a comma advances print zones. `LIST` shows the program. Enter a replacement `30 ...` line to edit line 30, or enter just `30` to delete it. `Ctrl–C` interrupts execution. `CONT` resumes some stopped programs if their state has not changed.

Try `PRINT 6*7`, `PRINT SQR(81)`, and `PRINT LEFT$("APPLE",3)`. Only the first two characters of a variable name are significant; avoid names containing keywords. `$` denotes a string, `%` an integer variable, and ordinary numeric variables use floating point. Parentheses index arrays or group arithmetic.

```basic
NEW
10 READ N
20 IF N=0 THEN END
30 GOSUB 100
40 GOTO 10
100 PRINT N;" SQUARED IS ";N*N
110 RETURN
200 DATA 2,3,4,0
RUN
```

`READ` consumes `DATA`; `RESTORE` rewinds the data pointer. `GOSUB` remembers where to return; `GOTO` only jumps. False `IF` skips the rest of its logical line. Applesoft has no `ELSE`. Separate statements with `:`; a display wrap is still one input line.

On a writable DOS disk, try `SAVE MYDEMO`, `CATALOG`, `NEW`, `LOAD MYDEMO`, then `RUN`. Disk commands come from DOS, not the BASIC interpreter. `INIT` erases a target disk, so it is not needed to save a program on an already formatted disk.

```basic
GR
COLOR=12
HLIN 0,39 AT 10
FOR Y=0 TO 39:VLIN 0,Y AT Y:NEXT Y
TEXT
HOME
```

This draws low-resolution lines and returns to text. For a memory experiment, `PRINT PEEK(768)`, `POKE 768,42`, then `PRINT PEEK(768)` again. Decimal 768 is `$0300`, a common scratch-program area; do this before putting a machine-language program there.

### Applesoft statements and immediate commands

This grouped reference covers the original ROM's documented vocabulary. Syntax fragments `TO`, `STEP`, `THEN`, `AT`, `FN`, `TAB(`, and `SPC(` belong to the forms below, not standalone commands. Device operations need the corresponding hardware; this workbench has no cassette/printer connection.

| Names | Syntax / example | Purpose and caveat |
| --- | --- | --- |
| `NEW` | `NEW` | Clear BASIC source and variables in RAM. |
| `LIST` | `LIST`, `LIST 10,100` | Display source lines. |
| `DEL` | `DEL 10,100` | Delete a line range; a bare line number deletes one line. |
| `RUN` | `RUN`, `RUN 100` | Clear variables and start, optionally at a line. |
| `CONT` | `CONT` | Continue after a resumable stop; editing/errors can invalidate it. |
| `CLEAR` | `CLEAR` | Clear variables/stacks but retain source. |
| `END`, `STOP` | `END`, `STOP` | End normally or stop with a line report. |
| `LET` | `LET X=3`, `X=3` | Assignment; LET is optional. |
| `DIM` | `DIM A(20),N$(5)` | Allocate arrays; indexes begin at zero. |
| `PRINT`, `?` | `PRINT "X=";X`, `? X` | Output; `?` abbreviates PRINT when entering source. |
| `INPUT` | `INPUT "NAME";N$` | Read and parse typed values. |
| `GET` | `GET K$` | Read one key without Return. |
| `FOR`, `TO`, `STEP`, `NEXT` | `FOR I=1 TO 9 STEP 2` then `NEXT I` | Counted loop; default step 1. |
| `IF`, `THEN` | `IF X>3 THEN 100` or `IF X>3 THEN PRINT X` | Branch or execute statements when true. |
| `GOTO` | `GOTO 100` | Jump to a numbered line. |
| `GOSUB`, `RETURN` | `GOSUB 100`, `RETURN` | Call/return from a BASIC subroutine. |
| `ON` | `ON N GOTO 100,200` or `ON N GOSUB 100,200` | One-based selection among destinations. |
| `POP` | `POP` | Discard the latest GOSUB return record without returning. |
| `DATA`, `READ`, `RESTORE` | `DATA 2,"APPLE"`, `READ N,A$`, `RESTORE` | Literal data, sequential consumption, pointer reset. |
| `REM` | `REM A COMMENT` | Rest of logical line is a comment. |
| `DEF FN`, `FN` | `DEF FN F(X)=X*X`, `PRINT FN F(3)` | Define/call a numeric one-argument function. |
| `ONERR`, `RESUME` | `ONERR GOTO 900`, `RESUME` | Install an error handler; retry failing statement. Stack/error state needs care. |
| `TRACE`, `NOTRACE` | `TRACE`, `NOTRACE` | Execution-line tracing on/off. |
| `HOME` | `HOME` | Clear text window and home cursor. |
| `HTAB`, `VTAB` | `HTAB 10:VTAB 5` | Set text column/row, normally one-based. |
| `NORMAL`, `INVERSE`, `FLASH` | `INVERSE:PRINT "APPLE":NORMAL` | Text attributes. |
| `TEXT` | `TEXT` | Select text display. |
| `GR`, `COLOR=` | `GR:COLOR=12` | Low-resolution graphics and color. |
| `PLOT` | `PLOT 10,10` | Low-resolution point. |
| `HLIN`, `VLIN`, `AT` | `HLIN 0,39 AT 10`, `VLIN 0,39 AT 10` | Horizontal/vertical low-resolution lines. |
| `HGR`, `HGR2`, `HCOLOR=` | `HGR:HCOLOR=3`, `HGR2` | Clear/select hires page 1 mixed or page 2 full graphics; set drawing color. |
| `HPLOT` | `HPLOT 0,0 TO 100,100` | High-resolution point/connected segments. |
| `DRAW`, `XDRAW` | `DRAW 1 AT 100,80`, `XDRAW 1` | Draw/XOR a loaded shape. |
| `ROT=`, `SCALE=` | `ROT=0:SCALE=1` | Shape rotation and scale. |
| `SHLOAD` | `SHLOAD` | Load a shape table from cassette, not DOS. |
| `SPEED=` | `SPEED=255` | Character-output speed. |
| `PR#`, `IN#` | `PR#0`, `IN#0` | Select slot/built-in output or input; DOS can hook these. |
| `POKE` | `POKE 768,42` | Write a memory byte; wrong addresses can crash the guest. |
| `CALL` | `CALL -151` | Enter machine code; -151 enters the monitor. |
| `WAIT` | `WAIT A,M,X` | Wait until `(PEEK(A) XOR X) AND M` is nonzero; omitted X is zero. Can wait forever. |
| `HIMEM:`, `LOMEM:` | `HIMEM: 32768`, `LOMEM: 4096` | Set BASIC memory boundaries; can destroy variables/conflict with resident code. |
| `&` | `&` | Call an installed ampersand-vector extension. |
| `LOAD`, `SAVE` | `LOAD`, `SAVE` | ROM cassette program I/O; DOS intercepts the names for disk files. |
| `STORE`, `RECALL` | `STORE A`, `RECALL A` | Cassette numeric-array I/O, not disk save/load. |

### Applesoft functions and operators

| Group | Names / examples | Meaning |
| --- | --- | --- |
| Sign/rounding | `SGN(X)`, `ABS(X)`, `INT(X)` | Sign (-1/0/1), magnitude, floor toward negative infinity. |
| Powers/logs | `SQR(X)`, `EXP(X)`, `LOG(X)` | Square root, e to a power, natural log; respect domains/range. |
| Trigonometry | `SIN(X)`, `COS(X)`, `TAN(X)`, `ATN(X)` | Radian functions and inverse tangent. |
| Pseudorandom | `RND(1)`, `RND(0)`, `RND(-1)` | Next value, repeat previous value, reseed from negative argument. Not security randomness. |
| Strings/characters | `LEN(A$)`, `ASC(A$)`, `CHR$(65)` | Length, first-character code, character from code. |
| Slicing | `LEFT$(A$,N)`, `RIGHT$(A$,N)`, `MID$(A$,S,N)` | Left/right portion or one-based substring; MID$ length can be omitted. |
| Conversion | `STR$(X)`, `VAL(A$)` | Number to string; parse numeric prefix of string. |
| Memory/code | `PEEK(768)`, `USR(12)`, `FRE(0)` | Read byte, call installed user-function hook, free BASIC memory/string garbage collection. USR depends on installed software. |
| Screen/input | `SCRN(10,10)`, `PDL(0)`, `POS(0)` | Low-resolution color, paddle position, horizontal cursor position. |
| Print formatting | `PRINT TAB(10);X`, `PRINT SPC(5);X` | Advance to column or emit spaces within PRINT. |
| Arithmetic | `+`, `-`, `*`, `/`, `^` | Add, subtract/negate, multiply, divide, exponentiate; use parentheses to show order. |
| Comparison | `=`, `<`, `>`, `<=`, `>=`, `<>` | Number/string comparison; Applesoft true is 1 and false is 0. |
| Logic | `AND`, `OR`, `NOT` | Truth operations, not CPU bitwise operations. |
| Concatenation | `A$+B$` | Join strings within Applesoft's length limits. |

This is **Applesoft**, not Integer BASIC or CP/M MBASIC. Integer BASIC lacks floating point and many string/graphics forms; MBASIC has different commands, file I/O, and limits. Follow the manual for the interpreter on your disk.

### Apple DOS 3.3 commands

These are DOS services, separate from BASIC keywords. From a BASIC program, prefix a command string with `CHR$(4)`, for example `PRINT CHR$(4);"CATALOG"`. Resident software can alter that control character.

| Command | Example | Effect / caveat |
| --- | --- | --- |
| `CATALOG` | `CATALOG`, `CATALOG,D2` | List disk files. |
| `LOAD`, `SAVE`, `RUN` | `SAVE MYDEMO`, `LOAD MYDEMO`, `RUN MYDEMO` | Save/load a BASIC program or load and run it. |
| `BLOAD`, `BSAVE`, `BRUN` | `BSAVE DEMO6502,A$300,L$15`, `BRUN DEMO6502` | Load/save/run binary files; address and length are command options. |
| `RENAME`, `DELETE` | `RENAME OLD,NEW`, `DELETE OLD` | Rename or delete a file. |
| `LOCK`, `UNLOCK` | `LOCK MYDEMO`, `UNLOCK MYDEMO` | DOS file lock flag, not cryptographic protection. |
| `OPEN`, `CLOSE` | `OPEN DATA`, `CLOSE DATA` | Open/close text files; random access needs a record length such as `,L40`. |
| `READ`, `WRITE`, `APPEND` | `READ DATA`, `WRITE DATA`, `APPEND DATA` | Direct BASIC input/output through an open text file; APPEND positions for additions. |
| `POSITION` | `POSITION DATA,R2` | Advance within a text file; options depend on access mode. |
| `EXEC` | `EXEC COMMANDS` | Read commands from a text file as input. |
| `INIT` | `INIT HELLO` | Format/erase a disk and save current program as its startup file. |
| `FP`, `INT` | `FP`, `INT` | Select floating-point or Integer BASIC if available; can replace the program. |
| `MAXFILES` | `MAXFILES 3` | Reserve DOS file buffers and reduce BASIC memory. |
| `MON`, `NOMON` | `MON C,I,O`, `NOMON C,I,O` | Enable/disable command/input/output monitoring. |
| `PR#`, `IN#` | `PR#6`, `IN#0` | DOS-aware slot I/O; slot 6 can enter disk boot firmware. |
| Options | `,S6,D1,V254`, `,A$300,L$15`, `,R3,B0` | Slot/drive/volume, address/length, record/byte; available options depend on command. |

### Two Applesoft quines

A **quine** prints its complete source without reading a source file or asking BASIC to `LIST` it. These are two approaches. Enter `NEW` before each, enter the numbered lines, then `RUN`. Both printed their exact two source lines in the original Apple IIe Applesoft ROM. Display wrapping does not end an input line.

#### Quine 1: READ and DATA

```basic
1 READ A$:PRINT A$:PRINT CHR$(50);CHR$(32);CHR$(68);CHR$(65);CHR$(84);CHR$(65);CHR$(32);CHR$(34);A$;CHR$(34)
2 DATA "1 READ A$:PRINT A$:PRINT CHR$(50);CHR$(32);CHR$(68);CHR$(65);CHR$(84);CHR$(65);CHR$(32);CHR$(34);A$;CHR$(34)"
```

DATA stores the printing line; the second PRINT builds `2 DATA ` and quotes that stored text. `CHR$(34)` supplies a quotation mark.

#### Quine 2: a string describes the printing line

```basic
10 A$="20 PRINT 10;CHR$(32);CHR$(65);CHR$(36);CHR$(61);CHR$(34);A$;CHR$(34):PRINT A$"
20 PRINT 10;CHR$(32);CHR$(65);CHR$(36);CHR$(61);CHR$(34);A$;CHR$(34):PRINT A$
```

Line 10 stores line 20. Line 20 constructs `10 A$=` plus quoted text, then prints that text as line 20. Unlike the READ/DATA version, this stores the printing line directly in a variable. A self-LIST trick or executable-memory dump is a different exercise.

## CP/M on the Apple II

### Boot and commands

Use an **Apple II Microsoft SoftCard CP/M 2.2** boot disk in Drive 1, then power on or use Ctrl–Open Apple–Reset. PCPI StarCard/Appli-Card disks, including the previously inspected STARDISK, require different hardware. Sharing a Z80 does not make an MSX or Amstrad system disk compatible.

| Command | Built in or utility file? | Example / use |
| --- | --- | --- |
| `DIR` | CCP built in | `DIR`, `DIR B:*.COM`: list filenames. |
| `TYPE` | CCP built in | `TYPE README.TXT`: display text. |
| `REN` | CCP built in | `REN NEW.TXT=OLD.TXT`: rename. |
| `ERA` | CCP built in | `ERA OLD.TXT`: delete. |
| `SAVE` | CCP built in | `SAVE 1 TEST.COM`: save one 256-byte memory page starting at 0100H; does not assemble source. |
| `USER` | CCP built in | `USER 1`, `USER 0`: select file user area, not an authenticated identity. |
| Drive | CCP syntax | `B:` switches drives; `B:HELLO` executes on B without changing the default drive. |
| `STAT` | Needs STAT.COM | Disk/file information; options depend on utility version. |
| `PIP` | Needs PIP.COM | `PIP B:COPY.TXT=A:ORIG.TXT`: destination on the left. |
| `ED`, `ASM`, `DDT` | Need their COM files | Editor, 8080 assembler, debugger; not guaranteed by a boot disk. |
| `M80`, `L80` | Need their COM files | Microsoft assembler/linker, with Z80 syntax mode in M80. |

Ctrl–C often aborts/returns through a warm boot; follow your manual's disk-change refresh instructions. Ctrl–S pauses many console listings; another key resumes. Text traditionally ends with Ctrl–Z (`1AH`). CP/M loads `.COM` at `0100H`; type its base name to run it.

### CCP, BDOS, BIOS, TPA, and trust

| Part | Role | Try |
| --- | --- | --- |
| CCP | Reads commands, loads transient programs | Identify commands that work without utility files. |
| BDOS | Common file/directory/console services | Compare calls that avoid hardware-specific code. |
| BIOS | Machine-specific console and disk adaptation | Identify the hardware assumptions in a different machine's CP/M disk. |
| TPA | Transient-program area, normally from 0100H | Explore the lack of memory protection between programs and system code. |
| Low-memory entries | Warm boot at 0000H; BDOS at 0005H | Separate the calling convention from enforced protection. |
| SoftCard | Shared memory and CPU handoff between Z80 and Apple code | Trace which processor handles application instructions and Apple I/O. |

`CALL 0005H` is an ordinary call into system code, not a privilege-changing instruction. CP/M user areas organize files without modern user/process/memory isolation. These distinctions help separate an interface convention from a security boundary.

### Activity ideas

CP/M conventions and programming interfaces influenced 86-DOS/MS-DOS compatibility. Separately, Dave Cutler and other DEC engineers brought DEC-system experience, including VMS, to Windows NT. A direct VMS → CP/M → DOS → Windows family tree would erase those different relationships. A microcomputer could also run terminal software connected to VMS or Unix: the terminal ran locally, while host programs ran remotely.

[Parmaster's interview](https://wherewarlocksstayuplate.com/interview/episode-6-jason-snitker-aka-parmaster/) recalls CP/M and Gary Kildall, plus modem/BBS activity. It does not name his specific CP/M terminal program or establish that terminal work dominated his use. The disk-protection history below explains his handle and the Jedi Hackers connection.

| Topic | Something to try |
| --- | --- |
| Operating systems | Trace a COM call through BDOS to BIOS; compare it with an Apple ROM call. Identify portable interfaces and shared-memory assumptions. |
| Operating systems | Compare CP/M USER areas with authenticated identities/permissions. Separate naming from enforced authority. |
| Networking | Follow XMODEM's 128-byte blocks, sequence/complement bytes, error check, ACK/NAK, and timeouts. Lose an ACK: recognize/ACK the duplicate without appending its data twice. |
| Network security | A transmission checksum detects errors; it does not authenticate the sender. Compare those goals in a file-transfer protocol. |
| Network security | Compare a clean and infected disposable disk's files, directory, boot code, and execution paths. Distinguish observed behavior from static expectations. |
| History | Trace disk → terminal → BBS → PAD/packet network → host, recording where each program executes. |

Sources: [Christensen's XMODEM description](https://www.tuhs.org/Usenet/comp.sources.unix/1985-April/001117.html), [MS-DOS Encyclopedia](https://www.pcjs.org/documents/books/mspl13/msdos/encyclopedia/section1/), and [Cutler oral history](https://archive.computerhistory.org/resources/access/text/2018/10/102717163-05-01-acc.pdf). Real serial/modem/Internet BBS connections remain a future feature.

## Assembly

Assembly names CPU instructions symbolically; an assembler produces bytes. A monitor accepts/examines bytes. `ORG` sets the origin; `DB`/`.BYTE` declare data; labels name addresses. These are assembler facilities, not CPU instructions. Directive and numeric notation vary between assemblers.

### 6502: Apple DOS and the built-in monitor

Boot clean DOS 3.3 and reach `]`. Enter these logical lines; `CALL -151` enters the `*` monitor.

```text
CALL -151
300:A2 00 BD 0E 03 F0 06 20 F0 FD E8 D0 F5 60 C8 C5 CC CC CF 8D 00
300G
```

It prints HELLO and returns. Symbolically, the bytes mean:

```asm
        ORG $0300
        LDX #$00
NEXT    LDA MESSAGE,X
        BEQ DONE
        JSR $FDF0
        INX
        BNE NEXT
DONE    RTS
MESSAGE .BYTE $C8,$C5,$CC,$CC,$CF,$8D,$00
```

X indexes the string; zero terminates it. `$FDF0` is direct ROM screen output. `$FDED` first follows an output vector that DOS/software can intercept; that path has additional register conventions. Here direct output preserves our X loop. Apple screen characters use the high bit, so `$C8` prints H. The original IIe ROM monitor accepts bytes and disassembles them. A DOS disk can also load an older monitor and mini-assembler with Integer BASIC, as described below.

Return to DOS and save/reload:

```text
3D0G
BSAVE DEMO6502,A$300,L$15
BRUN DEMO6502
```

That complete path was tested with the original ROM/Disk II core. For symbolic editing, [S-C Macro Assembler](https://w.txbobsc.com/scsc/) is a preserved Apple tool; choose DOS 3.3/original-6502 material and its matching manual.

#### The Integer BASIC mini-assembler

A DOS 3.3 disk that loads **INTBASIC** can provide a mini-assembler even on this
original IIe. Save any current BASIC program first. From a fresh boot, use
Ctrl–Reset if needed to leave the disk menu, then enter:

```text
INT
CALL -151
F666G
```

The prompts change from `]` to `>` to `*` to `!`. At `!`, enter:

```text
300:LDA #$41
```

It assembles `A9 41` at `$0300`. This path was tested on the repaired DOS 3.3
disk. Subsequent instructions can begin with a space instead of another
address. `$FF69G` leaves the mini-assembler for the Monitor. It accepts
mnemonics and numeric addresses; symbolic labels need a full assembler.

This facility comes from the disk-loaded Integer BASIC/older-monitor image.
It requires that image to be present in bank-switched RAM. The original IIe's
80-column initialization (`PR#3`) can replace that RAM monitor, so start from
a fresh boot and avoid activating it first. The [Apple IIe Reference Manual,
mini-assembler section](https://mirrors.apple2.org.za/ftp.apple.asimov.net/documentation/misc/A2%20REF%20MAN%20030-0357-B%201982.pdf#page=138)
describes the requirements and entry sequence. A disk-resident assembler such
as S-C supplies another route with labels and source editing.

#### 6502 registers and flags

| Register / area | Width | Role |
| --- | --- | --- |
| A | 8 bits | Accumulator for arithmetic/logic/data. |
| X, Y | 8 bits each | Indexes, counters, selected transfers. |
| PC | 16 bits | Instruction/program counter. |
| S / SP | 8 bits | Stack pointer; memory `$0100`–`$01FF`, downward-growing. |
| P | Status byte | N,V,reserved,B-stack-image,D,I,Z,C. |
| Zero page | `$0000`–`$00FF` | Short addressing/indirect pointers shared by ROM, DOS, BASIC and user code. |
| Vectors | `$FFFA`–`$FFFF` | NMI, Reset, IRQ/BRK address pairs in ROM. |

| Flag | Meaning / caveat |
| --- | --- |
| N | Negative, normally result bit 7. |
| V | Signed overflow; BIT copies operand bit 6. |
| B | BRK/PHP versus interrupt stack-image convention, not an independent persistent hardware flag. |
| D | BCD mode for ADC/SBC; CLD selects binary arithmetic. |
| I | Maskable IRQ disable, not NMI/Reset disable. |
| Z | Zero result/test. |
| C | Carry; subtraction/compare use it to indicate no borrow. |

#### All addressing modes

| Mode | Example | Meaning |
| --- | --- | --- |
| Implied | `CLC`, `RTS` | Operand/action is implicit. |
| Accumulator | `ASL A` | Operate on A. |
| Immediate | `LDA #$41` | Literal byte. |
| Zero page | `LDA $06` | First-256-byte address. |
| Zero page X | `LDA $20,X` | Add X, wrap in zero page. |
| Zero page Y | `LDX $20,Y` | Selected Y-indexed forms. |
| Absolute | `LDA $0300` | 16-bit address. |
| Absolute X | `LDA $0300,X` | Add X to base. |
| Absolute Y | `LDA $0300,Y` | Add Y to base. |
| Indexed indirect | `LDA ($20,X)` | Add X in zero page, fetch pointer. |
| Indirect indexed | `LDA ($20),Y` | Fetch zero-page pointer, add Y. |
| Relative | `BNE LOOP` | Signed -128..127 from next instruction. |
| Absolute indirect | `JMP ($0300)` | Fetch destination pointer; NMOS page-boundary wrap quirk applies. |

Not every instruction supports every mode. Page crossings/taken branches affect timing; read-modify-write bus accesses can affect I/O. `$` denotes hex; 16-bit addresses are stored low byte first.

#### All 56 documented NMOS mnemonics

| Family | Mnemonics | Operation |
| --- | --- | --- |
| Load/store | `LDA`, `LDX`, `LDY`, `STA`, `STX`, `STY` | Load registers or store them. |
| Transfer | `TAX`, `TAY`, `TXA`, `TYA`, `TSX`, `TXS` | Copy between defined register pairs. |
| Stack | `PHA`, `PHP`, `PLA`, `PLP` | Push/pull A or status. |
| Arithmetic | `ADC`, `SBC` | Add with carry/subtract with borrow. |
| Logic/test | `AND`, `ORA`, `EOR`, `BIT` | AND/OR/XOR or test flags. |
| Compare | `CMP`, `CPX`, `CPY` | Set subtraction flags without storing difference. |
| Increment/decrement | `INC`, `DEC`, `INX`, `DEX`, `INY`, `DEY` | Change memory/X/Y by one. |
| Shift/rotate | `ASL`, `LSR`, `ROL`, `ROR` | Shift/rotate A or memory using carry. |
| Branch | `BCC`, `BCS`, `BEQ`, `BNE`, `BMI`, `BPL`, `BVC`, `BVS` | Test C clear/set, Z set/clear, N set/clear, V clear/set. |
| Jump/call | `JMP`, `JSR`, `RTS` | Jump, call, return. |
| Interrupt | `BRK`, `RTI` | Software interrupt/interrupt return; BRK saves a return past its padding byte. |
| Flags | `CLC`, `SEC`, `CLD`, `SED`, `CLI`, `SEI`, `CLV` | Clear/set carry, decimal, IRQ-disable; clear overflow. |
| Other | `NOP` | No documented register/memory operation. |

`BRA`, `STZ`, `PHX`, `PLX`, `PHY`, `PLY`, `TSB`, `TRB`, accumulator INC/DEC, and zero-page-indirect forms are later 65C02 features. Undocumented NMOS opcodes are separate from this 56-mnemonic reference.

#### A true 6502 assembly quine

Included: [complete source](./examples/6502/quine.asm), [raw binary](./examples/6502/quine.bin), and [monitor input](./examples/6502/quine-monitor.txt). It prints its instruction/directive prefix, formats a stored representation of that prefix as `DB` source lines, then prints `FINISH:`. This reproduces the entire source, not a disassembly or executable-memory dump.

On the host, `python3 examples/build_examples.py` regenerates it without external packages. The small included assembler supports only the example's forms: `ORG $6000`, colon labels, `DB`, and low/high-byte `<`/`>` expressions. The quine is 1,046 bytes at `$6000`, using `$06`–`$09` as scratch.

Save any current BASIC work first: this program overwrites part of BASIC's memory area at `$6000`. At DOS `]`, enter `NEW`, then `CALL -151`, then enter/paste the monitor file's address/data lines in order. Its final `6000G` runs the program. Keep each address/data line intact. The screen scrolls; the last source lines and `FINISH:` remain when it returns to `*`. Save/reload with:

```text
3D0G
BSAVE QUINE6502,A$6000,L$416
BRUN QUINE6502
```

Native original-ROM execution emitted its entire **4,675-byte source**, comparing CR console newlines as LF source newlines. To change the program and regenerate its quoted representation, edit `PREFIX6502` in the helper; editing only the generated source or data breaks the relationship. See [example build/run instructions](./examples/README.md).

### Z80: Microsoft SoftCard CP/M

The supplied [Teaching-CPM.po](./Teaching-CPM.po) is an original **nonbootable data disk**, containing HELLO.COM, QUINE.COM, and QUINE.ASM. It contains no CP/M operating system, ROM, or third-party utility. Boot your own compatible CP/M disk in **Drive 1**, mount this disk in **Drive 2**, and at `A>` enter:

```text
DIR B:
B:HELLO
B:QUINE
```

HELLO prints a line; QUINE prints its entire source and returns. Both were loaded/executed from the second Disk II through the native SoftCard/CP/M core. B: must map to slot 6, drive 2; consult your CP/M configuration if its mapping differs.

#### HELLO and assembler syntax

```asm
        ORG 0100H
        LD C,9
        LD DE,MESSAGE
        CALL 0005H
        RET
MESSAGE DB 'HELLO',13,10,'$'
```

Its [17 machine-code bytes](./examples/z80/hello.com) are:

```text
0E 09 11 09 01 CD 05 00 C9 48 45 4C 4C 4F 0D 0A 24
```

BDOS function 9 uses DE for a `$`-terminated string. RET follows CP/M's initial-stack return convention. For arbitrary characters, including `$`, use BDOS function 2 with the byte in E, as the quine does.

The verification boot disk lacks DDT/ASM/M80. They are not required to run this example data disk. To assemble inside CP/M, select a tools disk with the appropriate assembler/linker. Standard **ASM/DDT use Intel 8080 mnemonics**: `MVI C,9` and `LXI D,MESSAGE` correspond to Zilog `LD C,9` and `LD DE,MESSAGE`. M80 supports Z80 syntax with `.Z80` mode; follow its [manual](https://www.s100computers.com/Software%20Folder/Assembler%20Collection/Microsoft%20M80%20Manual.pdf) and matching linker instructions. Do not mix dialects or assume a boot disk includes an assembler.

#### Registers and flags

| Register / state | Width | Role |
| --- | --- | --- |
| A,F / AF | 8+8 bits | Accumulator/flags, pushable as a pair. |
| B,C / BC | 8+8 bits | General pair; B also counts DJNZ/block operations. |
| D,E / DE | 8+8 bits | General pair; common BDOS arguments. |
| H,L / HL | 8+8 bits | General pair/common memory pointer. |
| AF′,BC′,DE′,HL′ | Alternate set | EX AF,AF′ exchanges AF; EXX exchanges BC/DE/HL. |
| IX,IY | 16 bits each | Indexed addresses with signed-byte displacement. |
| SP,PC | 16 bits each | Downward-growing stack/instruction address. |
| I | 8 bits | Mode-2 interrupt-vector page. |
| R | 8 bits | Refresh register; fetches update its low seven bits. |
| IFF1,IFF2,IM | Interrupt state | Enable latches/mode 0,1,2; not general byte registers. |

| F bit | Name | Meaning |
| --- | --- | --- |
| 7 | S | Sign, normally result bit 7. |
| 6 | Z | Zero. |
| 5,3 | Undocumented bits | Outside this documented reference. |
| 4 | H | Half carry; used by decimal adjust. |
| 2 | P/V | Parity/overflow depending on instruction; special/block forms have defined exceptions. |
| 1 | N | Subtract flag for decimal adjust. |
| 0 | C | Carry/borrow/shifted-out bit. |

#### Complete documented mnemonic families

| Family | Mnemonics | Forms / meaning |
| --- | --- | --- |
| Load | `LD` | Register/immediate, register/register, defined indirect/direct/indexed memory, 16-bit pairs, special A/I/R transfers. |
| Stack/exchange | `PUSH`, `POP`, `EX`, `EXX` | Stack pairs; exchange DE/HL, AF/AF′, stack word with HL/IX/IY, alternate BC/DE/HL. |
| Block copy | `LDI`, `LDIR`, `LDD`, `LDDR` | Copy a byte/repeat, move pointers up/down, decrement BC. |
| Block compare | `CPI`, `CPIR`, `CPD`, `CPDR` | Compare A with successive memory; adjust HL/BC, optionally repeat. |
| Arithmetic | `ADD`, `ADC`, `SUB`, `SBC`, `INC`, `DEC`, `NEG`, `DAA` | Byte/selected word arithmetic, increment/decrement, negate A, decimal adjust. |
| Logic/compare | `AND`, `OR`, `XOR`, `CP`, `CPL` | Logic into A, compare with A, complement A. |
| Carry | `SCF`, `CCF` | Set/complement carry with defined H/N effects. |
| A rotates | `RLCA`, `RRCA`, `RLA`, `RRA` | Circular/through-carry A rotations; flags differ from CB forms. |
| General rotate/shift | `RLC`, `RRC`, `RL`, `RR`, `SLA`, `SRA`, `SRL` | Register/(HL)/documented indexed memory forms; SRA preserves sign, SRL inserts zero. |
| Nibble rotate | `RLD`, `RRD` | Rotate nibbles between A and (HL). |
| Bits | `BIT`, `SET`, `RES` | Test/set/reset bit 0–7. |
| Jump/loop | `JP`, `JR`, `DJNZ` | Absolute/indirect jump, relative jump, decrement B then relative jump if nonzero. |
| Calls | `CALL`, `RET`, `RST` | Call/return, conditional forms, fixed low-vector restart calls. |
| Interrupt returns | `RETI`, `RETN` | Interrupt/NMI return and specified interrupt-enable behavior. |
| Interrupt control | `DI`, `EI`, `IM` | Disable/enable maskable interrupts; choose interrupt mode. EI is delayed. |
| Input | `IN`, `INI`, `INIR`, `IND`, `INDR` | Port input or block input with pointer/counter updates. |
| Output | `OUT`, `OUTI`, `OTIR`, `OUTD`, `OTDR` | Port/block output, optionally repeating. |
| Other | `NOP`, `HALT` | No operation; halt pending qualifying interrupt/reset. |

All documented mnemonics appear above; operands/opcodes are grouped. Undocumented SLL, IXH/IXL/IYH/IYL forms and aliases are separate. The SoftCard accesses Apple devices through shared memory/CPU handoff; generic port-I/O code does not create a serial interface.

| Operand / prefix | Example / caveat |
| --- | --- |
| Register/immediate | `LD A,B`, `LD A,65`, `LD HL,0100H`. |
| Indirect/direct | `LD A,(HL)`, `LD A,(1234H)`; parentheses mean memory. |
| Indexed | `(IX+d)`, `(IY+d)`, signed d -128..127; only defined combinations. |
| Relative | JR/DJNZ displacement from next instruction. |
| Conditions | NZ,Z,NC,C,PO,PE,P,M for JP/CALL/RET; JR supports only NZ/Z/NC/C or unconditional. |
| CB | Bit, shift, rotate families. |
| ED | Extended arithmetic, block, port, interrupt, special-register forms. |
| DD / FD | IX/IY forms; DD CB / FD CB include displacement for indexed bit/shift/rotate memory. |
| Unprefixed | Base set, including 8080-compatible core. |

Use the [Zilog manual](https://www.zilog.com/docs/z80/um0080.pdf) for each form's operands, flags and timing; the [MOS 6500 programming manual](https://lbaeza.neocities.org/mcs6500/) is the corresponding original 6502 reference.

#### A true Z80 assembly quine

The [complete source](./examples/z80/quine.asm) and [QUINE.COM](./examples/z80/quine.com) use the included helper's small `ORG $0100`/colon-label/DB dialect, not claimed M80/S-C source compatibility. `python3 examples/build_examples.py` rebuilds them and Teaching-CPM.po.

The 992-byte program prints its source prefix, prints that prefix's stored bytes as `DB` declarations, then prints `FINISH:`. It does not read QUINE.ASM or use a listing/disassembler. Individual-character BDOS output allows `$` in source. Source LF becomes console CR/LF.

Native CP/M loaded **B:QUINE.COM from Drive 2** and its real BDOS calls emitted the complete **4,508-byte assembly source exactly**, after newline normalization. `TYPE B:QUINE.ASM` displays the separately stored source for comparison; the executable never opens it. Change code and representation independently to explore the fixed point.

## Elk Cloner: technical guide and experiments

[Open the standalone reading guide](./docs/elk-cloner.md).

This guide accompanies
[The Program with a Personality](https://arxiv.org/abs/2007.15759).
It maps the public v2.0 listing to DOS and the Apple IIe, supplies annotations
for reading the assembly, and separates source expectations from measurements.

### Identify the specimen before comparing results

The [public assembly listing](https://github.com/agiacalone/elk-cloner-malware/blob/main/elk_cloner.a6502.asm)
was examined as Git blob `71daa30a889be0866b00337b8fb91fbe5b4dda51`.
The address map below was derived from that listing. It is not a claim that
every image named ElkCloner.dsk contains identical bytes. Record your disk's
SHA-256, DOS revision, resident version/serial, initial counter, write-protection
state, and the exact reset/command sequence for each experiment.

With that v2.0 resident at an Applesoft `]` prompt:

```basic
PRINT USR(12)
```

This displays the stored boot count. For the other display shortcuts:

```basic
PRINT USR(10)
PRINT USR(11)
```

These invoke the poem and version/serial display, respectively.
They are command-like side effects of the installed USR handler; do not assume
the printed count is a normal Applesoft function return value.

To set the stored count to 49 on the selected writable working disk:

```basic
CALL 37241
POKE 46015,49
CALL 37249
PRINT USR(12)
```

The CALLs are READ at `$9179` and WRITE at `$9181`; `$B3BF` is the counter in
the VTOC buffer. Reading first preserves the rest of the sector. Writing makes
the buffered change persistent on the working disk. `USR(12)` reads again, so
using POKE alone would be overwritten by the old disk value. The next infected
boot increments 49 to 50. The workbench's **Set count** button types exactly
these four commands, with the entered byte substituted; it does not reboot.
It assumes DOS is ready, this resident layout is present, and the intended disk
is selected by DOS/RWTS. Highlighting a disk on the workbench shelf does not
select its drive inside DOS: READ/WRITE retain the I/O table's drive byte at
`$B7EA`. The final visible guest readback is the confirmation.

The public handler also recognizes `USR(13)` as an explicit clone operation.
That changes the selected working disk; it is not a count-display command.

### Counter manifestations and their triggers

The following table summarizes the schedule in **Figure 3 of
[The Program with a Personality](https://arxiv.org/abs/2007.15759)** directly,
with trigger details from the examined v2.0 listing. The count is the value
**tested after the infected boot increments it**. At 79 it is then reset to zero.

Setting the stored count alone does not execute a manifestation. To reach an
effect at N, store N−1 and boot; the helper itself always stores exactly the
number entered. Reset hooks need a subsequent Ctrl–Reset.

| Count | Hex | What happens | Trigger / technical detail |
| ---: | --- | --- | --- |
| 1–9 | 01–09 | No additional manifestation. | Resident hooks and replication remain active. |
| 10 | 0A | Ctrl–Reset enters the Monitor instead of DOS. | Installs `$FF69` in the reset vector. |
| 15 | 0F | Text appears inverted. | Writes `$3F` to text mask `$32`; `NORMAL` restores ordinary output. |
| 20 | 14 | Brief speaker click. | Three reads of `$C030`; the click can be difficult to hear among drive sounds. |
| 25 | 19 | Text flashes. | Writes `$7F` to `$32`; `NORMAL` restores ordinary output. |
| 30 | 1E | CATALOG's file-type letters are swapped. | Applesoft/binary and text/Integer BASIC identifiers are interchanged; inspect CATALOG. |
| 35 | 23 | Normal Ctrl-D DOS command strings print instead of executing. | Changes the DOS introducer to Ctrl-E: `$AAB2` becomes `$85`. |
| 40 | 28 | Ctrl–Reset causes an endless loop. | Reset enters a `JMP $0300` loop. Cold reset or power off/on recovers. |
| 45 | 2D | LIST runs the BASIC program; SAVE reports PROGRAM TOO LARGE. | The paper describes the protection flag; this listing writes `$80` to `$D6`. |
| 50 | 32 | Ctrl–Reset displays the Elk Cloner poem. | Installs PRPOEM as reset handler; a startup program can replace that handler. |
| 55 | 37 | The paper reports a changed disk-calibration sound. | `$BDD3` becomes `$FF` (255); it affects the DOS recovery/recalibration path. |
| 60 | 3C | Another calibration-sound variation. | The same operand becomes `$20` (32). |
| 65 | 41 | The disk boots into the Monitor. | DOS dispatch becomes a jump to `$FF69`; BOOTUP returns through that dispatch. |
| 70 | 46 | A third calibration-sound variation. | The calibration operand becomes `$10` (16). |
| 75–78 | 4B–4E | Four successive automatic reboots. | Each branch jumps to slot-6 boot ROM `$C600`, advancing the counter again. |
| 79 | 4F | The stored counter resets to zero. | Reads the VTOC, clears its counter byte, and writes it back. |
| 11–14, 16–19, 21–24, 26–29, 31–34, 36–39, 41–44, 46–49, 51–54, 56–59, 61–64, 66–69, 71–74 | — | No additional counter-triggered manifestation. | These are the intervening ordinary values; replication can still happen. |

Zero is the initial/reset stored state; the next infected boot normally tests
1. Values 80–255 are not normally reached in the examined reset-at-79 cycle;
manually forcing a value is a separate experiment, with byte wrap at 255.

The calibration rows reproduce the paper's reported sound effects. The source
changes a RAM operand in a DOS recovery path, replacing the original `$60`
(96). The controlled checks below establish different stepper sequences when
that path runs; they do not establish changed initial slot-ROM seeking on every
corresponding boot. Full infected-image audio behavior remains to be measured.

Power off/on creates fresh RAM while preserving mounted working disks. A cold
boot reloads DOS, but booting the same infected disk also runs Elk again and
increments its counter. Use a clean DOS disk for a clean resident state.
The paper also says the poem returns every eightieth boot; reconcile that
wording with reset at 79 and automatic reboots when studying a chosen specimen,
rather than substituting a different counter algorithm.

### Source, memory, and disk map

| Region / object | Location in the examined layout | Meaning |
| --- | --- | --- |
| Resident version byte | `$9000` | VERSN, initially 2 in the listing |
| Resident entry | `$9001` | HIMEM and installation of DOS hooks |
| Main resident code/data | `$9000` through the `$94xx` page | Command wrappers, VTOC I/O, USR interface, text, and manifestations |
| Loader page | `$9500` | LOADER; later brought into its DOS boot-time execution location |
| Applesoft USR vector | `$000A`–`$000C` | Replaced with a jump to USRCMD |
| Reset vector | `$03F2`–`$03F4` | Handler/checksum maintained through the ROM routine at `$FB6F` |
| VTOC sector buffer | `$B3BB` onward | Counter at `$B3BF`, identification at `$B3C0`, version marker at `$B3C2` |
| DOS RWTS I/O parameter table | `$B7E8` | Track `$B7EC`, sector `$B7ED`, buffer `$B7F0/1`, command `$B7F4` |
| DOS read/write entry | `$B7B5` | Called with the parameter-table pointer in A/Y using the listing's convention |
| VTOC on disk | Track 17, sector 0 | READ/WRITE use this sector |
| Resident pages copied by CLONE | Track 2, sectors 3 through 8 | Six pages, buffers `$9000` through `$9500`, written in reverse traversal order |
| Boot-sector modification | Track 1, sector 0 | Read into `$0200`; bytes at `$0280` patched to a jump into the loader path |
| Additional loader sector | Track 0, sector 10 | CLONE4 writes the `$9500` page here |

Disk track/sector numbers are logical DOS locations, not offsets you can apply
blindly to every container. `.do`/DOS-order and `.po`/ProDOS-order sector storage
differ; WOZ/NIB describe a lower-level representation. Check the image format
and actual sector contents before equating file offsets with this map.

### Annotated assembly reading route

Open the listing alongside this guide. Labels are the primary anchors; addresses
are specific to the examined layout. Read instructions as operations on machine
state, then identify the DOS/ROM contracts each operation relies on.

| Listing label / address | Annotation and questions to follow |
| --- | --- |
| HIMEM `$9001` | Lowers Applesoft's upper-memory boundary through `$4C/$4D`, reserving the resident region. Reserving that space keeps BASIC from overwriting the resident code. |
| DOPTCH `$9009` | Rewrites the DOS initialization/dispatch path. Compare bytes at `$A180` before and after installation. |
| RUNPTCH `$9018` | Changes the DOS RUN path. Follow the destination DOS routine in the matching DOS revision rather than assigning universal meaning to the address. |
| LODPTCH `$9027`, BLDPTCH `$9036`, CATPTCH `$9045` | Install jumps into LOD, BLOD, and CATALOG wrappers. These hooks cause apparently ordinary disk operations to enter resident code. |
| USRPTCH `$9054` | Installs USRCMD behind Applesoft's USR vector, turning a BASIC expression into an administrative interface. |
| BOOTUP `$9060` | Clears decimal mode, reads the VTOC, increments the counter, writes it, dispatches manifestations, and returns through DOS. Separate durable disk state from temporary RAM patches. |
| TESTON `$9074` | Clears FLAG1, checks the disk's version marker, and decides whether cloning is needed. A marker match is not a cryptographic integrity check. |
| LOD `$9090`, BLOD `$90A3` | Check/infect before continuing the original LOAD/BLOAD path. Trace both the infected and already-marked cases. |
| CATALOG `$90B6`, RETURN `$90CE` | Wrap the directory operation, conditionally clone, and clear selected buffer bytes before returning. Distinguish buffer housekeeping from disk writes. |
| CLONE `$90DA` through CLONE4 `$9161` | Mark the VTOC, write the resident pages, modify the DOS boot sector, and write the loader sector. Follow B7EC/B7ED/B7F1/B7F4 as a small explicit state machine. Carry branches after RWTS distinguish success from failure. |
| READ `$9179`, WRITE `$9181`, VTOC `$9186` | Select command 1/2 and common T17/S0 buffer parameters. These are the entry points used by the count-setting recipe. |
| PRINT `$91A8`, PRTMSG `$91BC`, PRTNUM `$91C3` | Follow pointer-based string output and the DOS numeric-output call. Character encoding and high-bit display conventions matter. |
| IDENT `$91E4`, FLAG1 `$91E5` | Distinguish the resident serial/identifier byte from temporary infection-decision state and the VTOC count. |
| USRCMD `$91E7` through USRERR `$921E` | Convert the BASIC argument and dispatch 10/11/12/13. Error paths enter DOS/BASIC handling rather than returning normally in all cases. |
| PRPOEM `$9243`, REPORT `$924E`, POEM `$925B` | Separate executable code from embedded text. A disassembler can incorrectly display text as plausible opcodes. |
| IOERR `$9326` | Follow the message, error beep, and DOS error return. An I/O failure can change the experiment's control flow. |
| DESTROY `$9340` through DEST18 `$9432` | Compare the counter and execute a single manifestation branch. Identify immediate effects, later command effects, and installed reset hooks separately. |
| LOADER `$9500`, LOAD1 `$951C` | Read the resident pages from T2/S3 onward, advancing both sector and memory page, then jump to HIMEM. Reconcile this with the earlier boot-sector patch and disk-sector map. |

For a concrete opcode example, each `LDA $C030` in DEST2 encodes `AD 30 C0`:
`AD` selects absolute LDA, while `30 C0` is the little-endian address. Its useful
effect is the I/O read that toggles the speaker; the loaded value is irrelevant
to the sound. This is an example of an address acquiring hardware meaning.

For a hook example, `4C` is an absolute JMP opcode. The two following bytes form
its destination. Compare the original DOS bytes with the modified bytes, then
follow execution, rather than treating an address table as an explanation.

The source uses assembler directives such as ORG, DFB and ASC. Check its
assembler's high/low-byte operator convention before assembling it with a modern
tool: do not silently assume the printed `<`/`>` convention matches your tool.
Directives are not 6502 opcodes. The example quines use a separately documented
small assembler dialect and do not assemble or redistribute the virus listing.

### What the sound checks establish

The emulator plays native speaker PCM and synthesizes mechanical drive sounds
from actual motor/phase-switch events. The latter is an acoustic approximation,
not a recording of a particular physical drive. No counter-based sound effect is
secretly substituted by the workbench.

For version 0.6.0, the three source-derived count-20 speaker reads were executed
on the real 6502/Apple I/O core and produced three toggles and native PCM.
The exact source-derived `$BDD3` writes were also exercised against the real DOS
3.3 recovery routines in a copy of the user-provided DOS disk.

The controlled recovery test set the same RWTS pointers and then ran the
BE95/BE5A position-and-seek sequence. Starting the modeled head at its stop gave:

| Case | `$BDD3` | CPU cycles in the tested sequence | Observed step/stop impacts |
| --- | --- | ---: | ---: |
| Original DOS operand | `$60` | 1,168,217 | 191 |
| Count-55 branch | `$FF` | 1,527,749 | 253 |
| Count-60 branch | `$20` | 425,961 | 63 |
| Count-70 branch | `$10` | 240,397 | 31 |

This demonstrates that those operands can produce different electrical drive
sequences through the existing sound path. It does not prove that every infected
boot reaches DOS's recovery path. The initial slot-ROM calibration is a separate
path. A selected infected image and an appropriate I/O/retry condition are still
needed for a full count-specific infected-disk experiment. No such image was
available in this workspace for this release; do not label the controlled test
as an end-to-end infected-boot measurement.

### Reproducible experiments

1. Save a clean master and record its checksum. Use a new memory-only working
   copy for each experiment and record the initial stored counter.
2. Boot and record the resident version/serial and observed counter. Use one
   chosen DOS revision and keep the reset/command sequence consistent.
3. For an intended effect at N, store N−1, read it back, then boot once. Record
   any automatic additional boots and the final stored value.
4. Compare RAM at the relevant address before/after and separately compare the
   working disk sectors. A RAM patch is not automatically a persistent patch.
5. Test the row's actual trigger, such as Ctrl–Reset or CATALOG. Capture what
   happened, including errors; do not infer success from the requested count.
6. Download the modified working image when preserving it, keeping the original
   master separate. Power off/on alone preserves working media in this app.
7. Compare observations with the paper and source. Keep unexplained differences
   as research questions rather than silently adjusting the expected result.

### Further analysis

Use the paper's Figure 3 for manifestations and its loading/residency discussion
as entry points. The table above provides a label-based route to the same
mechanisms and separates disk state, resident RAM, DOS hooks, and I/O effects.
Original annotations, exact specimen hashes, and experiment logs would provide
a stronger baseline than the public paper and transcription alone.

Two useful questions to resolve against a chosen original specimen are the
paper's loader-track reference versus the source's T0/S10 write, and counter
period wording versus the source's reset-at-79 and automatic reboots. These are
questions to investigate, not established errata. Also verify that every mapped
address and marker matches the chosen binary before attributing a difference to
the emulator.

Primary context: [paper](https://arxiv.org/abs/2007.15759),
[examined listing](https://github.com/agiacalone/elk-cloner-malware/blob/main/elk_cloner.a6502.asm),
[contemporary RISKS analysis and memory map](https://catless.ncl.ac.uk/risks/6/71),
and [Beneath Apple DOS](https://mirrors.apple2.org.za/Apple%20II%20Documentation%20Project/Books/Beneath%20Apple%20DOS.pdf).


## Disk copy protection and the cracking scene

Apple II publishers could use ordinary magnetic floppy disks with unusual
recordings and matching loader code. These four overlapping families did not
require electronics embedded in each disk or optical "burning."

### Four common protection techniques

| Technique | What the software checked | How copying or cracking could address it |
| --- | --- | --- |
| Nonstandard formats | Altered sector headers, checksums, synchronization patterns, or data layout that ordinary DOS copying missed. | Configure a format-aware bit/nibble copier, or convert using the original disk-reading routines. |
| Unusual track positions | Data at half-track or quarter-track positions, or in partial-track arrangements. | Follow the required head positions, or reorganize the recovered program for ordinary tracks. |
| Timing and alignment | Track length, nibble counts, or rotational relationships between tracks; correct sector bytes alone could be insufficient. | Preserve the required timing/alignment where possible, or change the program's verification checks. |
| Weak or "fake" bits | A region whose readings vary, exposing a copy that captured one fixed reading. | Preserve the unstable read behavior, or replace the software check after recovering the program. |

Weak bits could arise from deliberately sparse magnetic transitions: the
drive's analog read circuitry amplified noise, giving changing results.
"Weakly written sectors" is therefore only a rough description. Half-track
positions also do not mean that a wide drive head can store an independent
complete track at every intermediate position.

The contemporary [Copy II Plus v5 manual, Appendix B](https://mirrors.apple2.org.za/ftp.apple.asimov.net/images/disk_utils/copy_ii/Copy2Plus.v5.Docs.txt)
describes formats, head positioning and timing schemes. The preservation
engineer's [WOZ reference](https://applesaucefdc.com/woz/reference2/)
explains cross-track synchronization and weak-bit read behavior.

### Copying the recording versus changing the program

A configurable nibble copier tried to reproduce enough of the recording to
satisfy the original program. Its parameters selected disk-specific routines
and settings; one universal setting did not handle every protection.

A cracker could instead study the 6502 loader, reuse its RWTS (Read/Write
Track/Sector) routines to recover the contents, put them on a standard-format
disk, and change remaining checks. Format conversion and removing secondary
checks were separate jobs, as [Advanced Demuffin's documentation](https://mirrors.apple2.org.za/ftp.apple.asimov.net/images/disk_utils/Advanced%20Demuffin%201.5%20docs.txt)
explains. [4am's Passport](https://github.com/a2-4am/passport) is a modern
preservation tool that automates such work for supported schemes.

Sector images such as `.dsk`/`.do` omit physical details used by these schemes.
A suitable WOZ image and compatible emulation can preserve more of the original
recording, allowing some protected originals to run without program changes.

### Parmaster and the Jedi Hackers

Apple II cracking connected 6502 programming, disk-copy tools and the BBS scene.
ParMaster's [1998 Phrack profile](https://phrack.org/issues/54/phrack-prophile-on-the-parmaster),
quoting *Underground*, attributes his handle to the **Jedi Hackers**: their leader,
**sc0tch**, called him the "master of parameters" for his Apple IIe protection
work. **Par** later fit his X.25 interests because **PAR** was a command on
packet assembler/disassembler gateways. In his [2025 interview](https://wherewarlocksstayuplate.com/interview/episode-6-jason-snitker-aka-parmaster/),
he names **Copy II Plus** and **Locksmith** and recalls collecting and working
out parameters. These accounts connect him to those tools and practices; they
do not identify every crack he made. Both sources call the group **Jedi Hackers**;
equivalence with **The Jedi Masters** has not been established.

## Other possible sources of Apple II cybersecurity-related artifacts

These are leads. Catalogs establish preservation, not successful execution in this emulator. The specimens here have not been boot-tested here.

### Preserved specimens and contemporary reports

- [The Virus History Project](https://github.com/SnorreFagerland/virushistory) preserves specimens/images/documentation. Its [Apple DOS 3.3 folders](https://github.com/SnorreFagerland/virushistory/tree/main/collection/apple_ii_dos3.3) include Elk Cloner, Blackbird, Cancer DOS, D-DOS and Killer DOS. Some are prepared lab copies; Blackbird's VIRUS III filename does not authenticate it as Dellinger's Virus 3.
- [CyberAIDS](https://github.com/SnorreFagerland/virushistory/tree/main/collection/apple_ii_prodos/cyberaids/1_0) and [Festering Hate](https://github.com/SnorreFagerland/virushistory/tree/main/collection/apple_ii_prodos/festering_hate) are ProDOS SYS-infector candidates. Loose files need a ProDOS disk. Festering Hate's WARNING.VIRUS.txt is raw disassembly, not annotated original source.
- [Doomsday](https://github.com/SnorreFagerland/virushistory/tree/main/collection/apple_ii_prodos/doomsday) includes commented 6502 assembly, infected files and BASIC installers. A BASIC installer does not establish a BASIC-implemented virus.
- [Contemporary CyberAIDS analysis/Festering Hate reports](https://groups.google.com/g/comp.sys.apple/c/OfoeMIQwjPQ) provide context. These programs can destroy guest-disk files; retain clean masters. Trigger details vary by variant.

Rx.GS antivirus needs GS/OS; Apple.Rx v1 requires a 65802/65816. Neither should be assumed to run on this original 6502.

### Copy protection, forensics, and Parmaster

- [Copy II Plus images/parameter updates](https://mirrors.apple2.org.za/ftp.apple.asimov.net/images/disk_utils/copy_ii/) include version 5 and an April 1985 parameter disk. Its [original v5 manual](https://mirrors.apple2.org.za/ftp.apple.asimov.net/images/disk_utils/copy_ii/Copy2Plus.v5.Docs.txt) describes sector editing/maps/utilities on a 64K IIe.
- [Locksmith program/parameter disks](https://mirrors.apple2.org.za/ftp.apple.asimov.net/images/disk_utils/locksmith/) preserve another set of protection/copying tools.
- [Parmaster's own interview](https://wherewarlocksstayuplate.com/interview/episode-6-jason-snitker-aka-parmaster/) names both tools and recalls collecting/working out parameters. His personal parameter disk or a particular crack by him has not been located.
- [Passport](https://github.com/a2-4am/passport), by 4am, is modern open-source verification/copying software with inspectable assembly, documented for IIe/two 5.25-inch drives.

Plain sector `.dsk` images omit some protections; such experiments need suitable WOZ/NIB images and emulator behavior. These utilities have not been runtime-tested here.

### Assembly tools and source

- [S-C Software's author archive](https://w.txbobsc.com/scsc/) links runnable assembler disks/manuals and original source. Select original-6502 material; later work also covers 65C02/65816.

### CP/M and networking

- [Official Kermit CP/M archive](https://www.kermitproject.org/cpm.html) and [manual](https://www.kermitproject.org/cpkerm.txt): SoftCard CP/M 2.2 source, overlays and terminal/file-transfer documentation. Not a ready Apple disk; actual transfers need future serial/modem support.
- [Official GBBS Pro release/manual](https://gbbs.applearchives.com/gbbs-pro-2-4-software-manual/) and [source](https://github.com/callapple/GBBS-2.x): preserved BBS disks/software. Connections require future serial/modem support and a relay.
- [Paul Martin's 1993 account](https://groups.google.com/g/comp.os.cpm/c/afkf9J1WMjs/m/IV0QjUNCLNwJ): an unreleased Z80 experiment requiring CP/M Plus, not our CP/M 2.2 setup.
- [David Langford's April 1988 column](https://ansible.uk/ai/pcwplus/pcwp1988.html): a PCW experiment he did not release.

No verified publicly preserved virus ready for our SoftCard CP/M 2.2 setup was found. That does not establish that none exists. A Z80 alone does not make another platform's software compatible.

## Books, manuals, and further reading

- [Beneath Apple DOS (PDF)](https://mirrors.apple2.org.za/Apple%20II%20Documentation%20Project/Books/Beneath%20Apple%20DOS.pdf)
- [Apple IIe Technical Reference Manual — selected page](https://archive.org/details/Apple_IIe_Technical_Reference_Manual/page/n35/mode/2up)
- [Understanding the Apple II](https://archive.org/details/understanding_the_apple_ii)
- [Understanding the Apple IIe (PDF)](https://dmcmillan.co.uk/blog/apple-iie-without-a-keyboard/Understanding_the_Apple_IIe.pdf)
- [The Program with a Personality: Analysis of Elk Cloner, the First Personal Computer Virus](https://arxiv.org/abs/2007.15759)
- [Original MOS 6500 programming manual transcription](https://lbaeza.neocities.org/mcs6500/)
- [Zilog Z80 CPU manual](https://www.zilog.com/docs/z80/um0080.pdf)
- [Microsoft M80 manual](https://www.s100computers.com/Software%20Folder/Assembler%20Collection/Microsoft%20M80%20Manual.pdf)
- [Applesoft BASIC statement reference](https://www.calormen.com/jsbasic/reference.html) — this JavaScript implementation also lists extensions; read its footnotes before expecting an extension in the original ROM.

---

> *“Hacking is the art of esoteric quests, of priceless and worthless secrets.
> Odd bits of raw data from smashed machinery of intelligence and slavery
> reassembled in a mosaic both hilarious in its absurdity and frightening in its power.”*
>
> — **Dr. Who**, [*Phrack*, Issue 43](https://phrack.org/issues/43/phrack-pro-phile-on-doctor-who)
