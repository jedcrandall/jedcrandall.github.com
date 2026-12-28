# Apple //e Disk Lab

A beige Apple //e, green CRT and two Disk II drives on an '80s neon workbench. Drag local images or website disks onto the computer or either drive. Working disks keep their writes when ejected or reset. **Download copy** saves a working disk to your computer for later.

Version 0.6.1 adds a general-reader copy-protection/cracking history section,
Parmaster and Jedi Hackers context, a clearer Elk Cloner boot/effect schedule,
and the disk-loaded Integer BASIC mini-assembler route. The notes use
self-guided exploration language throughout.

Version 0.6.0 added mobile typing by tapping the display or **Keyboard**, an
Elk Cloner boot-count helper, readable Markdown tables, and expanded reference
notes covering BASIC, CP/M, 6502/Z80 assembly, quines, and historical artifacts.
The included original data disk contains HELLO and a source-printing Z80
quine; boot your own compatible CP/M disk first. Publishing now protects existing
deployed cheat-sheet edits with **keep / merge / quit** instead of overwrite.
The on/off switch, sticky modifiers, paddle, green/color monitor, subtle
Chainsmoker finish, and event-driven speaker/drive sounds remain available.

**Hosting:** the built app is entirely static, including CP/M, sound and working
disk downloads. See [GITHUB-PAGES.md](GITHUB-PAGES.md) for exact copy and publishing
commands. The optional Python HTTP server is only a local preview.

See [VALIDATION.md](VALIDATION.md) for the current test counts, native hardware
results, and exact source versions. Native checks use the real CPU and disk cores
with DOM/canvas surfaces supplied by a Node harness. The production webpack
build and interactive browser checks still need to run locally.

## Build on Linux

Requirements: Python 3.10+, Git, Node.js 20 or later, npm, and Internet access for the first build. There is no server application to install on your website.
Run the publishing helper on Linux or another supported POSIX system; it reports
an error on platforms that cannot safely anchor its directory writes, including
Windows.

```sh
python3 build.py
```

Then copy the completed site into your local website checkout:

```sh
python3 publish.py
```

At the prompt, type a directory such as
`/home/jedi/gitrepos/jedcrandall.github.com/appleiie`. Press **Tab** to complete
directory names, including paths with spaces. Missing destination directories
are created. Ordinary existing files prompt for **yes**, **skip**, **yes to all**, or
**quit**; pressing Enter skips that file. The helper copies all of `site/`'s
contents, including hidden files, notes, disks, bundles, and workers, directly
into the displayed destination. App files are never also copied into its parent
or sibling directories. It leaves unrelated files there alone. On upgrades,
it offers to remove obsolete generated Markdown license notices after their
replacement text notices have been copied; **yes to all** also approves those
announced removals. It reports copied, overwritten, skipped, and removed counts.
It works offline and does not
commit or push your website repository. Review and publish your Git changes as
usual; [GITHUB-PAGES.md](GITHUB-PAGES.md) includes the commands.

An existing deployment `notes.md` always has its own **keep / merge / quit**
choice, including after **yes to all**. Choose **merge** to add missing sections
and subsections while preserving local text; conflicting section bodies are
retained and listed for manual review. Repeating the merge does not append the
same sections again. Choose **keep** to leave that Markdown byte-for-byte as it
is. The publisher generates `notes.json` from the final deployed Markdown in
either case, so another generated file cannot replace your chosen notes.

You can also supply the directory as an argument:

```sh
python3 publish.py /home/jedi/gitrepos/jedcrandall.github.com/appleiie
```

Dependency installation disables automatic npm lifecycle hooks, restores complete
CPU/shader sources into their installed package directories, and builds those
packages explicitly. This avoids a CPU install hook trying to compile a packed
copy that omits `tsconfig.json`. The original source submodules remain intact.

The included `upstream.lock.json` and `z80.lock.json` pin the exact Apple2js and
Z80.js revisions checked for this release. The first build downloads those
sources and npm dependencies; later builds reuse the cache and locks. Use
`--ref` or `--z80-ref` explicitly to select a different source revision.

The build inspects the actual system and character ROM modules in that checkout,
selects an original Apple IIe pair, and enables the core's IIe mode. If only an
enhanced IIe pair is available it identifies that model explicitly. It fails with
the available-file list if it cannot find a suitable pair. The selected profile
is recorded in `dist/build-info.json`; it does not silently use an Apple II+ ROM.

The build compiles the core, its format worker, the lab interface, and a hardware self-test into `site/`. To use an already downloaded checkout with initialized submodules:

```sh
python3 build.py --upstream /path/to/apple2js
```

Put disk images **beside the project's `index.html` before building**. Every
capitalization of `.dsk` is recognized, as are the other supported floppy
formats. The build copies the images unchanged into `site/` and creates
`site/disks.json` automatically. Existing disk images in `site/` are also kept
and cataloged. Conflicting names or different contents under the same name fail
with an explanation instead of overwriting disks.

The source ZIP does not bundle Apple DOS or CP/M operating-system disks. Its
`Teaching-CPM.po` is an original **nonbootable data disk**, used in Drive 2 after booting
your own Microsoft SoftCard CP/M 2.2 disk in Drive 1. Put your other `.do` or
supported images beside `build.py` before building to offer them on the shelf.

```sh
cp /path/to/Boot.DSK .
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory site
```

Open <http://localhost:8000/>. A web page cannot enumerate a static server's
directory by itself; the build generates that list in advance. If you add images
to `site/` after a build, run `python3 tools/catalog.py site`. To remove an image
from publication, remove it from both the source directory and `site/` before
building again.

The npm shortcuts target the built directory too: `npm run serve` previews
`site/`, and `npm run catalog` refreshes its disk list after adding images there.

Edit `notes.md`, then rebuild to update the secret cheat sheet. It supports
headings, lists, code, emphasis, blockquotes, tables and Markdown links. Every link opens
in a new tab. The generated `notes.json` keeps its Markdown content intact when
the app is embedded in an existing Jekyll website.

On a phone or tablet, tap the Apple display or **Keyboard** to open the device's
keyboard. The keyboard is not opened automatically on startup. Use the drawn
Apple keyboard for sticky Ctrl/Shift/Apple keys, arrows, and Reset. Keyboard
composition, pasted text, Return, and Backspace enter the paced guest input
queue. Unsupported non-ASCII characters are skipped with a message.

The **Set count** field below Chainsmoker mode types the v2.0 counter commands
and a final `PRINT USR(12)`. Start at a ready infected DOS/Applesoft prompt with
the intended writable disk selected. The field stores the exact byte entered;
the next infected boot increments it. The button does not reboot the machine.

See the rainbow-Apple cheat sheet and [docs/elk-cloner.md](docs/elk-cloner.md)
for the technical reading guide, and [examples/README.md](examples/README.md)
for the original source-printing assembly quines and reproducible build steps.

For offline source checkouts, also provide the Z80 CPU source:

```sh
python3 build.py --upstream /path/to/apple2js --z80-upstream /path/to/Z80.js
```

## Check the real hardware integration

After building, visit <http://localhost:8000/core-selftest.html>. A successful test reports `"ok": true`. It checks:

- Real 6502-to-Z80-to-6502 ownership transfer through the native MMU and slot page.
- Shared Z80/6502 memory stores and an advancing peripheral clock during Z80 execution.
- Loading a small original 6502 boot sector through the Disk II ROM.
- Executing the boot program's stores to display memory.
- Writing track data using guest Disk II soft switches.
- Preserving that track through eject and reinsert.
- Retaining write protection after a reboot and blocking subsequent writes.
- Leaving the original disk buffer unchanged.
- Native Ctrl–Open Apple–Reset booting the same disk again.
- Disk-switch observations reaching the drive-noise path.
- Exporting the current working media into a valid downloadable image.
- Native speaker samples responding to speaker soft-switch toggles.

The fixture is original code generated by `src/boot-fixture.mjs`. It contains no Apple DOS or virus. It deliberately writes non-filesystem track data only to its blank test disk.

For an automated check with Python Playwright and Chromium available:

```sh
python3 tools/verify_browser.py --browser /usr/bin/chromium
```

If initialization reports a native state API mismatch, inspect `src/core-adapter.mjs` and `src/drive-snapshots.mjs` alongside the downloaded core's `js/cards/disk2.ts`. The adapter intentionally rejects unknown state layouts instead of silently losing disk writes. The self-test must pass before relying on compatibility or write-protection claims.

## Put it on your website

Run `python3 publish.py` to copy the built site into your local website directory,
then commit and push that repository. For a manual upload, copy **the contents of
`site/`** into the directory you want to serve, including `dist/` and every
generated JavaScript chunk and worker. Relative paths support deployment under a
directory such as `/retro/apple2/`.

The server only needs to serve static HTML, CSS, JavaScript, JSON, and binary disk files over HTTP or HTTPS. Serve `.js` as JavaScript and `.json` as JSON. Keep the disk images as binary bytes; use `application/octet-stream` when choosing their MIME type. No PHP, Node server, database, cross-origin isolation headers, service worker, or browser filesystem permission is required at runtime.

You can remove `core-selftest.html`, `dist/core-selftest.js`, and its source map from a public deployment after validation. Keep third-party license notices. Source maps are optional for runtime use.

Rebuilding refreshes the interface and runtime files in `site/`, preserves existing disk images, and regenerates their catalog.

License notices are published as UTF-8 `.txt` files, with their text preserved,
so an existing Jekyll website treats them as static files. Keep its root Jekyll
configuration; there is no need to add a repository-root `.nojekyll` for this
app. The included file belongs inside the app's own published directory.

The generated catalog has this shape:

```json
{
  "version": 1,
  "disks": [
    { "name": "Boot disk", "url": "boot.dsk" },
    { "name": "Another disk", "url": "Another%20Disk.dsk" }
  ]
}
```

All catalog images must be inside the page's directory or its subdirectories on the same origin. Arbitrary dropped URLs are not fetched. File names and disk names are rendered as text.

## At the computer

| Control | Behavior |
| --- | --- |
| Drop on computer | Insert the first image into Drive 1; add additional images to the shelf |
| Drop on a drive | Insert into that drive, saving the outgoing disk's current state |
| Click a drive | Insert the selected shelf disk, or open a local file picker |
| Ctrl + outline Apple + Reset | Ask the IIe ROM to boot again; keep the current machine and working disks |
| Ctrl-Reset | Reset execution while retaining RAM and disk contents |
| Power switch | Turn the computer off or on; switching on starts with fresh RAM and keeps working disks |
| Clickable modifier keys | Latch Ctrl, Shift, Open Apple, or Closed Apple; click again to release |
| Paddle icon | Open a mouse, touch, or keyboard paddle controller |
| Chainsmoker mode | Add subtle yellowing to the cream plastic; the checkbox is below Disk drive sounds |
| Eject | Move the current working disk back to the shelf without losing its changes |
| Clone | Make an independent copy of the disk's current contents, including mounted writes |
| Restore original | After ejecting, discard the disk's changes and use its source bytes |
| Protect / Unlock | Change the emulated disk's write-protect setting |
| Download copy | Serialize the current working disk, including mounted guest writes, to a local download |
| New session / browser reload | Discard all working copies, clones and machine memory |

Click the display to type. Return, Escape, Backspace, arrow keys, and Ctrl-letter
combinations go to the guest. Left Alt holds Open Apple; right Alt holds Closed
Apple. F2 sends Ctrl–Reset, and Shift+F2 sends Ctrl–Open Apple–Reset. The drawn
modifier keys latch when clicked, and the reset controls show the original key
chords with drawn fruit glyphs. Click Ctrl, Open Apple, then Reset to reboot
without holding keys down. Ordinary keys send a single press. For BASIC convenience, the UI uppercases
typed and pasted text. Paste uses the emulated keyboard latch. The CRT defaults
to green phosphor, with color available in the display selector.

A blank `.dsk` is an uninitialized sector image: use disk software inside the Apple II to initialize it. It is not automatically bootable.

Inserting a disk does not issue a reset, change power, or resume a paused
machine. A powered-on Apple IIe whose boot ROM is already waiting for a disk may
boot when one is inserted, as the original hardware does. This behavior remains
unchanged. For a deliberate cold start, switch power off, insert the disk, then
switch power on. Use Ctrl–Open Apple–Reset to ask the ROM to boot again while
retaining RAM.

## CP/M

Mount a bootable **Apple II Microsoft SoftCard CP/M** image in drive 1 and use
Ctrl–Open Apple–Reset. The guest bootloader activates the installed slot-4 Z80;
no CPU switch is required in the interface. A CP/M image for a different computer
will not boot as an Apple II disk. See [SOFTCARD.md](SOFTCARD.md) for the memory
map, CPU timing and compatibility limits. No CP/M disk is bundled.

## Sound and drive calibration

Sound is enabled by default, but browser audio begins after a click or keypress.
Use **Power** after that first gesture to hear the complete startup. Speaker and
drive sounds share the volume slider; the drive sounds have a separate checkbox.

The speaker plays the core's actual mono samples, with DC removal and a small
speaker-like frequency response. There is no prerecorded startup beep. Guest
accesses to `$C030`, including Elk Cloner's speaker-click effect, produce the
sound through the emulated IO.

Drive noise is synthesized from the real emulated motor, drive-select and
stepper-phase switches. The boot ROM's seek/calibration pulses produce its
characteristic rattle. Outward steps at the modeled stop make deeper clacks;
ordinary steps and motor whirr have different sounds. The short bright snap and
falling odd-harmonic resonance give each impact a belt-slap, rubbery rasp. Small bounded changes in
resonance, pitch and amplitude make consecutive calibrations vary slightly.
These are synthesized mechanical acoustics, not recordings of a physical drive.

Guest software that changes disk access or head-step patterns also changes this
noise. The sound code does not check Elk Cloner's boot count or invent a
virus-specific calibration effect. Acoustic variation changes neither disk data
nor native controller timing. Use 1× CPU speed for the original timing.

## Saving working disks

Each session disk has **Download copy**. A mounted disk is paused and captured
before export, so the download includes writes made since insertion. Exporting
an ejected disk uses its latest working snapshot and restores both physical
drive slots afterward. There is no fallback to the pristine website image if a
modified disk cannot be serialized.

The native image serializer is used when available. Standard nibble-track media
can also be exported as `.nib`; the actual filename reflects that format rather
than labeling nibble data `.dsk`. The NIB fallback preserves track bytes, pads
short tracks with `FF`, and refuses oversized tracks or unsupported bitstreams.
WOZ media needs a working native WOZ serializer. Unsupported exports report an
error instead of producing a truncated disk. Drag a downloaded image back onto
the page in a later session to continue using it.

## Disk-virus experiments

Boot the source disk containing the historical program you want to study. Access or swap in other writable working disks as that software expects. The guest executes the original 6502 code and writes to its emulated drives; there is no simulated infection button or host-side virus injector.

**Modified** means the emulator reported guest writes. It does not identify infection, the program responsible, or which bytes changed. Some programs write during ordinary startup. Infection and activation depend on the original program's conditions and this machine's compatibility.

Resident code can remain in RAM after Ctrl–Reset or a disk swap. Ctrl–Open Apple–Reset
lets the ROM boot again; **Power** creates fresh machine RAM. An infected boot disk
can load resident code again. Restoring an ejected disk alone does not clear
running code. New session discards memory and working disks; downloaded files
remain on your own computer.

## Where the bytes go

Original website images are fetched with GET, without credentials, with redirects
disabled. Local files are read into ArrayBuffers. Modified track snapshots stay
in page memory until you explicitly choose Download copy. The browser then saves
the resulting Blob using its ordinary download mechanism. There is no automatic
localStorage, IndexedDB, browser filesystem handle, service worker cache, or
server upload persistence.

The original source buffers are copied before loading, and source snapshots are defensively cloned before insertion and extraction. A single working copy cannot occupy both drives: clone it if you need two independent copies. Different tabs and visitors get independent sessions.

The guest is connected to the 6502 and Z80 CPUs, memory, display, keyboard, speaker and emulated floppy devices. No guest networking, host shell, file upload, clipboard-read, or host-directory mount is connected. This describes the supplied integration, not a guarantee against bugs in the browser or emulator.

## Scope and formats

The selected hardware is an Apple IIe using the ROM profile discovered at build
time, the core's IIe memory/video implementation, a speaker, keyboard, Open and
Closed Apple inputs, a slot-4 Microsoft Z80 SoftCard, and a 16-sector Disk II controller in slot 6 with two drives.
The upstream core is JavaScript/TypeScript. The on-screen paddle supplies a
joystick axis and button. Physical gamepad support, printer, serial, hard disks,
cassette and debugger UI are outside this integration.

The shelf accepts 35- and 40-track `.dsk` / `.do` / `.po` sector images, `.nib`, floppy `.2mg`, and minimally validated `.woz` containers. The upstream decoder is the final authority on each image. The native checks exercised a standard DOS-order boot fixture, NIB export, and a
ProDOS-order Apple II CP/M image. The other formats and unusual copy-protection
schemes still need image-specific testing. Hard-disk `.2mg` images, `.hdv`, 3.5-inch disks, archives and 13-sector disk images are not supported by this configuration. Per-image input is limited to 4 MiB; the catalog allows up to 256 images, fetched only when selected for use.

Native track snapshots retain changes without converting every swap back into sector files. Compatibility with unusual write patterns still needs real-image testing.

## Development and verification

```sh
npm test
```

This runs Node tests of the disk shelf, drive snapshot bridge, adapter with fake
hardware, reset/key handling, current disk export, transactional sessions,
speaker sample playback, mechanical sound scheduling, and catalog restrictions.
Python tests cover automatic mixed-case disk discovery, nested static hosting,
notes assets, Z80 provisioning, real offline npm dependency repair, build-time
ROM discovery, HTML contracts, and local publishing with overwrite prompts and
path completion. It does not run the downloaded emulator. Use
the hardware self-test separately.

`src/main.ts` supplies the upstream constructors. `src/core-adapter.mjs` connects them to the rest of the lab. `src/session.mjs` handles the pause/save/load/commit boundaries. `src/disk-shelf.mjs` owns source bytes and temporary working snapshots. `src/app.mjs` handles the page.

## Attribution

**Created by ChatGPT. Producer and Director jedimaestro@asu.edu.**

The wrapper code and original test fixture are provided under the included MIT license. [apple2js by Will Scullin](https://github.com/whscullin/apple2js), its CPU library, and its shader library retain their respective licenses. [Z80.js by Molly Howell and contributors](https://github.com/DrGoldfire/Z80.js) supplies the Z80 CPU under MIT. The build collects their notices as UTF-8 text in `dist/THIRD_PARTY_LICENSES.txt` and `dist/third-party/`, and records source provenance in `dist/build-info.json`.

Firmware and character ROM data imported by upstream, and any disks you add, have their own rights and provenance. The wrapper's MIT license does not relicense them. This source archive includes no Apple firmware, commercial disk collection, or virus collection.
