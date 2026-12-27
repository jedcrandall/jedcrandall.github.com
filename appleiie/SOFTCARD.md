# Apple II CP/M and the Z80 SoftCard

The machine includes an original Microsoft SoftCard interface in **slot 4**,
alongside the Disk II controller in slot 6. The guest selects the Z80 through
the real SoftCard memory interface. The Z80 and 6502 share the emulated Apple
memory, display, keyboard and drives; CP/M programs execute on the Z80 core.

## Booting

1. Obtain a bootable **Apple II Microsoft SoftCard CP/M** disk image that you
   have permission to use. A CP/M disk made for another computer is not an
   Apple II boot disk, even if its filename also ends in `.dsk`.
2. Mount the image in drive 1 and use **Ctrl–Open Apple–Reset**.
3. Allow the Apple boot code to load CP/M and transfer execution to the Z80.
   Mount a compatible application or data disk in drive 2 when needed.

Disk changes use the same local working copies and download controls as DOS
disks. Download changes before closing the page if you want to keep them.
No CP/M operating system or application disk is bundled.

## Implementation

The CPU is [Z80.js by Molly Howell and contributors](https://github.com/DrGoldfire/Z80.js),
under the MIT license. The build includes it in the static JavaScript bundle;
the browser does not download executable code from another site at runtime.
The built distribution includes its license and source provenance.

The SoftCard's address translation follows the original hardware arrangement:

| Z80 address | Apple address |
| --- | --- |
| `$0000–$AFFF` | `$1000–$BFFF` |
| `$B000–$DFFF` | `$D000–$FFFF` |
| `$E000–$EFFF` | `$C000–$CFFF` |
| `$F000–$FFFF` | `$0000–$0FFF` |

A write to `$C400–$C4FF` toggles ownership of the bus. The Z80 reaches that
page through `$E400–$E4FF`. Reads do not switch processors. The scheduler
stops the 6502 after its handoff instruction and resumes it when the Z80
hands the bus back. Z80 execution also advances the clock exposed to the
Apple peripherals.

This models the original SoftCard at instruction boundaries, with two Z80
T-states per Apple CPU cycle. It does not model every DMA phase or the later
SoftCard IIe's additional memory. Z80.js documents limitations in undocumented
`BIT` flags and does not generate physical DRAM refresh signals.

## Verification and limits

After building, `core-selftest.html` includes a native CPU handshake test: a
6502 `STA $C400` activates the actual Z80, the Z80 writes shared Apple screen
memory, and a Z80 store through `$E400` returns control to the 6502. It also
checks that device time advances while the 6502 is suspended. This catches an
upstream core that stops forwarding slot-ROM writes or changes its CPU API.

Development verification also booted an actual **Microsoft Apple II 56K CP/M
2.20B** disk through the original Apple IIe ROM and Disk II controller. It
reached `A>`, accepted `DIR` through the native keyboard latch, displayed the
complete disk directory, and returned to the prompt. It then loaded and ran
the external `STAT.COM` program, which reported `A: R/W, Space: 28k`, and
returned to `A>`. CP/M enabled the IIe's 80-column text display.
Ctrl–Open Apple–Reset then rebooted the same CP/M disk successfully.

Those checks used the actual downloaded Apple2js, cpu6502 and Z80.js source
under Node with DOM and canvas surfaces supplied by a verification harness.
They validate the processor, memory, firmware, drive and operating system
paths; they do not substitute for checking the final webpack bundle in a
browser. The test disk is not included. Other CP/M distributions and later
SoftCard variants may behave differently.

Hardware references:

- [Microsoft's description of the SoftCard memory map and CPU handoff](https://devblogs.microsoft.com/oldnewthing/20251104-00/?p=111758/).
- [The corresponding SoftCard bus implementation in izapple2](https://git.applefritter.com/Apple-2-Tools/izapple2/src/branch/master/cardZ80Softcard.go).
- [Z80.js API and documented CPU limitations](https://github.com/DrGoldfire/Z80.js/blob/master/README.md).
