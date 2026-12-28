# Elk Cloner: a technical reading and experiment guide

This guide accompanies
[The Program with a Personality](https://arxiv.org/abs/2007.15759).
It maps the public v2.0 listing to DOS and the Apple IIe, supplies annotations
for reading the assembly, and separates source expectations from measurements.

## Identify the specimen before comparing results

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

## Counter manifestations and their triggers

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

## Source, memory, and disk map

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

## Annotated assembly reading route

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

## What the sound checks establish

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

## Reproducible experiments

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

## Further analysis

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
