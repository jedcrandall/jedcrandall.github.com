# Odd bits of raw data

A few things to try at the Apple //e keyboard. These notes are editable: change **notes.md**, then build the site again.

## Elk Cloner: print the boot count

After booting an Elk Cloner v2.0 disk, type:

```basic
PRINT USR(12)
```

This reads the disk and prints its boot count. These examples refer to the v2.0 memory layout; other versions may differ.

## Elk Cloner: set the boot count

With that disk writable and Elk Cloner resident, this sets its count to **49**:

```basic
CALL 37241
POKE 46015,49
CALL 37249
PRINT USR(12)
```

The calls read and write the disk's VTOC. The POKE changes the count byte at `$B3BF`. Change **49** to the count you want. A POKE by itself only changes the buffer; `USR(12)` would read the old disk value back over it.

The next boot increments 49 to **50**. In v2.0, boot 50 arranges for **Ctrl–Reset** to display the poem. To print the poem directly, use:

```basic
PRINT USR(10)
```

- [Contemporary Elk Cloner analysis and memory map — RISKS Digest 6.71](https://catless.ncl.ac.uk/risks/6/71)
- [Elk Cloner source listing](https://github.com/agiacalone/elk-cloner-malware/blob/main/elk_cloner.a6502.asm)

## A small Applesoft BASIC quine

A **quine** prints its own source. Type `NEW` first, enter these two numbered lines, then type `RUN`. The two output lines reproduce the two input lines. Long lines wrap on the 40-column display; keep each numbered line together when entering it.

```basic
1 READ A$:PRINT A$:PRINT CHR$(50);CHR$(32);CHR$(68);CHR$(65);CHR$(84);CHR$(65);CHR$(32);CHR$(34);A$;CHR$(34)
2 DATA "1 READ A$:PRINT A$:PRINT CHR$(50);CHR$(32);CHR$(68);CHR$(65);CHR$(84);CHR$(65);CHR$(32);CHR$(34);A$;CHR$(34)"
```

`DATA` holds the first line as text. The first `PRINT` prints that line. The second builds the `2 DATA ` prefix, adds quotation marks with `CHR$(34)`, and prints the same text inside them. It uses no LIST command or source-memory inspection.

[Applesoft BASIC statement reference](https://www.calormen.com/jsbasic/reference.html)

## Books, manuals, and further reading

- [Beneath Apple DOS (PDF)](https://mirrors.apple2.org.za/Apple%20II%20Documentation%20Project/Books/Beneath%20Apple%20DOS.pdf)
- [Apple IIe Technical Reference Manual — selected page](https://archive.org/details/Apple_IIe_Technical_Reference_Manual/page/n35/mode/2up)
- [Understanding the Apple II](https://archive.org/details/understanding_the_apple_ii)
- [Understanding the Apple IIe (PDF)](https://dmcmillan.co.uk/blog/apple-iie-without-a-keyboard/Understanding_the_Apple_IIe.pdf)
- [The Program with a Personality: Analysis of Elk Cloner, the First Personal Computer Virus — Scott Levy and Jedidiah R. Crandall](https://arxiv.org/abs/2007.15759)

---

> *“Hacking is the art of esoteric quests, of priceless and worthless secrets.
> Odd bits of raw data from smashed machinery of intelligence and slavery
> reassembled in a mosaic both hilarious in its absurdity and frightening in its power.”*
>
> — **Dr. Who**, [*Phrack*, Issue 43](https://phrack.org/issues/43/phrack-pro-phile-on-doctor-who)
