# Validation record

## Version 0.6.1 — December 28, 2026

This revision changes reference content, general-reader wording, and the visible
version label; the emulation and input implementations remain unchanged.
The source notes include the copy-protection summary and cited Parmaster/Jedi
Hackers history, the paper-based boot/effect schedule with trigger caveats, and
the disk-loaded Integer BASIC mini-assembler route. The latter was exercised
on the repaired DOS 3.3 disk: INT, CALL -151, F666G, and `300:LDA #$41` assembled
`A9 41` at `$0300`. The PR#3/80-column monitor-replacement caveat comes from the
original Apple IIe Reference Manual.

Passed **10 notes-rendering checks and 11 frontend checks** for this patch.
The full 0.6.0 native verification record and production-build/device limitations
below still apply. Historical protection examples are descriptions and links;
no new protected software images are bundled.

## Version 0.6.0 — December 28, 2026

Passed **167 Node tests and 94 Python tests** (261 total), with the real optional
Z80 module enabled and no skipped Node tests. Coverage includes mobile input
transactions, raw control characters, pending-input handling, the exact Elk
counter command sequence, safe table rendering, notes merging and JSON
synchronization, example assembly/data-disk generation, static asset copying,
and existing disk/power/keyboard/audio regressions.

Independent review identified and fixed four mobile input issues before release:
Down Arrow being normalized into Return, duplicate Return across browser events,
duplicate noncancelable composition commits, and inconsistent sticky Ctrl reset
handling. Tests now exercise those specific event sequences. A real focused
textarea is activated synchronously by a touch-screen tap or Keyboard click;
it does not request a keyboard during page startup.

All **15 native hardware self-test checks** passed again using the pinned real
6502, Apple IIe ROM, Disk II and Z80 cores. Fresh power/RAM, preserved disks,
native paddle timing and shared Apple/button input checks also passed.

Both BASIC quines retain the exact source previously verified in the original
Applesoft ROM. New original assembly quines passed native execution: the 6502
prints its complete 4,675-byte source, and CP/M BDOS prints the Z80 program's
complete 4,508-byte source, after the documented newline normalization. The Z80
program and HELLO.COM loaded through Disk II Drive 2 from the new original
Teaching-CPM.po data disk under Microsoft CP/M 2.20B. No vendor OS is shipped.
The complete 6502 monitor-input file was also typed through the real guest
keyboard, its bytes checked, and its output verified; DOS BSAVE/BRUN reloaded
deliberately overwritten code, printed the source, and returned to usable BASIC.

Source-derived Elk count-20 instructions generated three native speaker toggles
and PCM. Applying the exact count-55/60/70 operand writes to the real DOS
BE95/BE5A recovery sequence produced respectively 253, 63 and 31 modeled
step/stop impacts, versus 191 with the original operand. This is a controlled
source/routine experiment, not an infected-disk boot. No chosen Elk image was
available here for a full counter-persistence or every-manifestation test.
The notes and standalone reading guide make this distinction explicit.

A real-notes publishing integration merged the previous release's notes plus a
local custom section with the expanded notes, retained both exact BASIC
quines and the final quote, synchronized notes.json, and stayed idempotent on a
second publish. Parent website files stayed unchanged. This copying test used
explicitly synthetic bundle fixtures only in a temporary test directory; no
placeholder runtime is included in the release.

**Remaining local checks:** the full production build was attempted but could
not fetch GitHub through this environment's certificate/network restrictions;
npm registry access is also blocked. It was not worked around by disabling TLS.
The installed Chromium launcher has no browser executable, so actual rendering,
audio permission behavior and iOS/Android keyboard appearance remain device
checks. The archive is complete source with original example binaries, not a
prebuilt emulator bundle. Run `python3 build.py`, preview `site/`, require
`ok: true` from `core-selftest.html`, and check typing and controls on the
phone or tablet you intend to use. No live GitHub Pages deployment was changed.

## Version 0.5.0 — December 26, 2026

Passed **146 Node tests and 76 Python tests** (222 total). The optional native
Z80 module was enabled; no Node tests were skipped.

Publishing tests exercise actual CLI copies for absolute, relative, and
trailing-slash destinations. Parent, sibling, and hidden files outside the
selected directory stay unchanged. Destination symlinks, escaping paths and
link-replacement races are rejected. Copies and temporary files are anchored
with POSIX directory handles. Overwrite/skip/yes-to-all/quit behavior remains
covered. The publisher requires supported POSIX operations, including those
available on Linux.

The GitHub Pages failure was traced to the published Z80 Markdown license in
Windows-1252. Its bytes were reconstructed and verified against the repository's
Git blob identity. A local migration run fed those exact bytes through the new
notice builder and publisher: the complete legal text survived as UTF-8 plain
text, its combined notice matched, the obsolete Markdown copy was removed after
replacement, and parent/sibling website contents stayed byte-identical.
Unit regressions also cover BOM-marked Unicode, invalid encodings, binary/NUL
notices, and colliding source notice names. No notices are silently discarded
or decoded with replacement characters.

Seven app-flow tests cover file-picker, disk shelf, website and drag-and-drop
insertion paths. Insertion does not explicitly request power, reset, reboot, or
an unintended resume. Normal native boot-ROM polling remains unchanged, as
requested after the user's clarification. The runtime emulation, mounting,
keyboard and power modules are byte-identical to version 0.4.0.

Chainsmoker colors are lighter, with a yellowed cream finish. Interactive visual
verification remains pending because this workspace has no working Chromium.
The production webpack build and a live Pages deployment were not run for this
revision. Rebuild locally, publish, approve removal of the obsolete generated
Markdown notice, then commit and push the website changes. The earlier native
hardware results below describe the unchanged emulator integration.

## Version 0.4.0 — December 26, 2026

Passed **139 Node tests and 64 Python tests**. The optional downloaded-Z80 test
was enabled with `APPLE2LAB_Z80_CORE=.build-cache/generated/z80-core.cjs`;
no Node tests were skipped in that run. New checks cover real off/on state,
fresh RAM with preserved disk writes and protection, failed-start recovery,
queued power requests, combined Apple/game-button inputs, clickable sticky
modifiers, keyboard and paddle release behavior, audio activation, notes
typography, and the publishing helper's completion and overwrite choices.

The publisher was tested against temporary directories with nested files,
dotfiles, spaces, existing files and unrelated destination contents. The root
build wrapper forwards arguments to the existing builder. The existing HTTP
preview and mixed-case catalog regressions also pass.

All **15 shipped hardware self-test checks** passed again using the actual
pinned Apple2js, CPU6502 and Z80 sources and original IIe ROM described below.
CP/M 2.20B booted again, listed files with `DIR`, ran `STAT.COM`, and rebooted
through Open-Apple Reset.

A separate real-core run checked the new power and paddle APIs. Power off
prevented both manual CPU execution and scheduled frames. Power on created
fresh CPU/RAM while preserving both inserted images, writes and protection.
The retained disk then booted after another off/on cycle. Paddle positions
0, 0.5 and 1 produced native timer counts of 0, 125 and 251 iterations;
the paddle button and Open Apple could each hold the shared button line while
the other was released.

The separately supplied `DOS3311-full-height-paddle.do` modifies the user's
repaired disk, changing 57 bytes in four same-length Little Brick Out BASIC
lines. Boot tracks, catalog, allocation, Brian's Theme and the other 29 files
remain byte-identical. Native execution booted the disk, ran Brian's Theme,
and drew the paddle on all 40 playfield rows. Nine top/middle/bottom collision
probes across minimum/middle/maximum paddle settings reflected at the left
boundary without losing a life and restored the bar after departure. A fresh
game continued for 15 million additional cycles without losing a life.
The source archive includes usage notes for that separate disk image.

**Remaining verification:** the production npm/webpack build and interactive
browser rendering still need a local run. This workspace has no working
Chromium binary. Native hardware runs used DOM/canvas surfaces, and the control
tests dispatched events through a DOM fixture; these do not establish pixel
appearance, browser audio permission, or real pointer/download behavior.
After `python3 build.py`, serve `site/` locally and require `ok: true` from
`core-selftest.html` before hosting it.

## Version 0.3.1 — December 26, 2026

Fixed the npm shortcuts to use the generated website. `npm run serve` now serves
`site/`, so the page reads the built notes and disk catalog beside its own HTML.
`npm run catalog` now indexes disk images in `site/` rather than the source root.
The explicit Python commands in the deployment guide already targeted `site/`.

Two new regressions pass: an actual HTTP preview with deliberately conflicting
source-root and built assets returns the built page, notes, catalog and disk;
an actual `npm run catalog` invocation discovers a newly added mixed-case disk
inside `site/` and leaves the source directory unchanged. All seven existing
catalog tests also pass. These checks exercise the preview and catalog repair;
they do not rebuild the emulator bundle. Power-switch and shell-aging requests
remain pending and are not part of this repair.

## Version 0.3.0 — December 22, 2026

Passed **126 Node tests and 44 Python tests**, with no skipped tests when the
fetched Z80 CPU is selected. This includes the real Z80 instruction/state smoke
check, dual-processor lifecycle, automatic disk discovery and copying, Markdown
links/dialog behavior, nested static HTTP serving, and the prior session,
export, write-protection and sound checks.

The actual upstream sources were acquired and executed in Node 24 for this
revision:

- apple2js: `ee0aed25f73c69d0245e86a2a5fccb3324c3056c`
- its CPU6502 submodule: `dca469ab95e38a3fa1a63e95be2f65aa155dc86d`
- Z80.js: `2207d7c6a8b42246ea12efbf9dba8b2adf010437`
- Original `apple2e` system ROM and `apple2e_char` character ROM from that source.

These exact Apple2js and Z80.js revisions are pinned in the shipped source locks.
The verification harness transformed TypeScript to ESM, removed erased type
imports, and matched the upstream compiler's constructor-field initialization
order. It supplied canvas/DOM surfaces and disabled the unused WebGL path.
The 6502, Z80, MMU, RAM, ROM, keyboard, video-mode and Disk II behavior came from
the actual cores; emulation instructions were not replaced with test doubles.

**All 15 checks in the shipped hardware self-test passed** against those real
cores: native CPU handoff and return, shared-memory stores and device clock,
booting the original single-sector fixture through the Disk II ROM, native
Open-Apple reboot, mechanical-switch observation, guest track writes and dirty
notification, eject/reinsert, valid current-image export, protection surviving
power cycle, unchanged source bytes, and varying native speaker PCM.

A real **Apple II Microsoft 56K CP/M 2.20B** image from the izapple2 test resources
booted through Disk II to `A>` and accepted `DIR` through the native keyboard
latch. CP/M listed its disk directory and returned to the command prompt.
It also loaded and ran the external `STAT.COM` program, reported disk space and
returned to `A>`. The run exercised both CPUs, with about 708 bus ownership
transfers. CP/M also
enabled the real IIe 80-column display. That disk was used only for verification;
it is not included in this source archive or the build output.

The two-line quine in `notes.md` was entered through the native keyboard and
executed by the actual Applesoft ROM. Its output reproduced both source lines.
The Elk Cloner boot-count example follows the linked v2.0 analysis/source map;
it has not been independently exercised against an Elk Cloner disk here.

**Remaining verification:** the npm/webpack production build and an interactive
browser run could not be performed in this workspace. GitHub source access was
available through the connected app; npm packages and a working Chromium binary
were unavailable. The Node hardware run does not test webpack chunk/worker URLs,
browser audio permission, visual rendering or download gestures. Run
`python3 tools/build.py`, then visit `core-selftest.html` in the built site and
require `ok: true`; use the included browser verifier if Playwright is installed.

Mechanical sounds are event-driven synthesis, with a revised bright snap and
falling, rough resonance. No physical-drive recording comparison is claimed.
One CP/M distribution passing does not establish compatibility with every
CP/M application, disk format or copy-protection scheme.

The dated sections below record earlier revisions and their then-current limits.

## Apple IIe / CRT / audio / downloads revision — December 15, 2026

The complete unit/fixture suite passes: 108 Node tests and 28 Python tests.
All JavaScript modules parse; TypeScript entrypoints parse after type stripping.

New coverage includes:

- Actual-file IIe ROM profile selection and build environment/provenance output.
- Open/Closed Apple inputs, held-key reset sampling, warm reset versus power cycle.
- Fresh capture of mounted disk writes, native binary export, NIB fallback,
  reimport validation, and unchanged drive mappings on export success/failure.
- Speaker PCM routing, DC-removal/low-pass filters, first-gesture context
  activation, no duplicate native listeners, and pause/mute/reset cleanup.
- Motor/stepper observations, outward calibration clacks, guest-cycle timing,
  small bounded acoustic variation, and queue/source cleanup.
- New frontend controls, accessible SVG Apple keys and the default green CRT.

A DOM event probe with a stub native adapter also exercised download filenames
and bytes, first-gesture sound, Alt/Apple keys, F2/Shift+F2, Power, volume and mute.

The browser hardware self-test now checks native Open-Apple rebooting, mechanical
switch observation, valid image export and native speaker samples in addition
to its original boot/track-write/protection checks. This expanded real-core test
has **not** run in this workspace: upstream downloads and a working Chromium
binary remain unavailable here. No pixel/screenshot or physical-drive sound
matching claim is made. Mechanical acoustics are synthesized from drive events.

## Disk label callback repair — December 15, 2026

Added the required DiskII `label` callback, which the adapter previously omitted.
The callback intentionally leaves display names to the disk shelf UI. Native
notifications during disk insertion and state restore can now call it safely.
Regression coverage makes the fake native require the callback and notify it
across load, eject, reinsert and reboot. This addresses the reported callback
exception; actual upstream boot/write testing is still unverified here.

## Dependency build repair — December 15, 2026

Fixed the reported CPU install failure: its npm-packed file dependency can omit
`tsconfig.json` while still running a `tsc --build` install hook. Installation now
uses `--ignore-scripts`, restores complete local CPU/shader sources into the
installed package directories, and runs their build scripts explicitly.

A real offline npm regression fixture reproduced the missing-config failure and
passed with the correction. Additional tests verify symlink removal cannot remove
the original submodule, and copied packages omit Git metadata and nested
`node_modules`. This verifies the dependency installation repair; compiling and
boot-testing the actual upstream emulator remains unverified here.

## Initial source validation

Validated in the authoring workspace on December 11, 2026 (America/Phoenix).

## Passed

- 48 dependency-free Node unit tests: immutable disk source buffers, memory-only snapshots, disk cloning, eject/reinsert, duplicate mounts, native-state layout validation, write-protection settings, rollback and pause/resume, catalog URL restrictions and read-only fetches.
- 15 Python tests: catalog generation, file-name encoding, build locking and deployment behavior, and HTML structure/accessibility/CSP contracts.
- JavaScript syntax checks for every source module. TypeScript entrypoint syntax was checked after stripping types with Node's built-in parser; this is not TypeScript type checking or upstream import resolution.
- Original boot-sector fixture generation: a 143360-byte disk with a single-sector 6502 boot program.

The core-adapter unit tests use explicitly fake native hardware. They prove wrapper invariants, not real Apple II emulation.

## Blocked

`python3 tools/build.py` failed while resolving the upstream Git revision because the environment's network policy returned HTTP 403 for GitHub. GitHub source archives, raw GitHub sources and npm registry downloads were also unavailable. No emulator bundle or successful upstream version lock was generated.

The installed Chromium launcher also lacks its actual browser executable in this workspace. No browser screenshot or interactive DOM session was verified.

## Required before considering this ready to host

1. Complete the build with GitHub/npm access, or use a complete existing upstream checkout.
2. Run `core-selftest.html` in a browser, or `python3 tools/verify_browser.py`, and require `ok: true`.
3. Resolve any native API/state mismatch identified by the adapter or test.
4. Check the intended real disk images, including their write behavior, with the target browsers.

The package contains all wrapper implementation and test code, but remains an unverified emulator integration until these checks succeed.
