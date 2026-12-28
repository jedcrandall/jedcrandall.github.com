# Publish the Apple IIe lab on GitHub Pages

The published app is entirely static. GitHub serves its files; each visitor's
browser runs the Apple IIe, Z80/CP/M emulation, sound, temporary disk writes and
local disk downloads. You do not run Python, Node, or a listening server process
on the live website. The optional Python HTTP server is only a local preview.

## Build the publishable directory

For an upgrade, unpack this release into a fresh project directory. Copy the
disk images you want to keep offering from your previous project or deployment
directory beside the new `build.py` **before building**. The generated catalog
lists this build's collection; existing deployment images are retained as files
but are not automatically imported into a newly built catalog. Publishing's
**merge** choice preserves your deployed cheat-sheet additions.

From the unzipped project directory:

```bash
cd ~/Downloads/apple2-lab
python3 build.py
```

The project ships with `upstream.lock.json` and `z80.lock.json`, which pin the
Apple IIe emulator and Z80.js CPU source to these exact commits:

| Source | Pinned commit |
| --- | --- |
| apple2js | `ee0aed25f73c69d0245e86a2a5fccb3324c3056c` |
| DrGoldfire/Z80.js | `2207d7c6a8b42246ea12efbf9dba8b2adf010437` |

The first build downloads those versions and their npm dependencies; later
builds reuse the cached sources. Keep both lock files with the project.
`--ref` and `--z80-ref` deliberately replace the corresponding source pin. If
you already have complete source checkouts:

```bash
python3 build.py --upstream /path/to/apple2js --z80-upstream /path/to/Z80.js
```

The build runs a small real Z80 CPU instruction/state check before bundling it.
This checks the fetched CPU interface; CP/M disk compatibility also needs the
browser hardware test and an Apple II SoftCard CP/M disk image.
No CP/M operating-system disk image or private test fixture is included in the
published app. The supplied `Teaching-CPM.po` is a **nonbootable data disk** for
Drive 2; first boot your own compatible CP/M system disk in Drive 1.

Put the disk images you want to offer beside the project's `index.html` before
running the build. For example:

```bash
cp ~/Downloads/ElkCloner.dsk .
python3 build.py
```

The build recognizes `.dsk`, `.DSK`, `.DsK`, and every other capitalization. It
also recognizes the other supported floppy formats. Images immediately beside
the app are copied unchanged into `site/`, and `site/disks.json` is generated
automatically. Existing images already in `site/` are retained and included.
No upload or server-side directory listing is needed by the visitor.

The source ZIP does not include Apple DOS disks. If you have a separate `.do`
image, put it beside `build.py` before building; it is discovered the same way.

If an image beside the source has the same name as an existing `site/` image but
different bytes, the build stops and asks you to choose or rename one. It also
rejects names differing only by case. It never silently overwrites either disk.
To stop publishing an image, remove it from both the source directory and the
`site/` collection, then build again.

Edit `notes.md` before building to change the hidden cheat sheet. The build keeps
that Markdown source and generates `site/notes.json` for the browser renderer.
This prevents an existing GitHub Pages/Jekyll configuration from rewriting the
runtime cheat-sheet asset into an HTML page.

## Copy the build into your website checkout

The publishing helper runs on Linux or another supported POSIX system. Windows
is not supported by its directory-write protections.

After the build succeeds, run:

```bash
python3 publish.py
```

At the prompt, enter the directory where the app should appear. For example:

```text
/home/jedi/gitrepos/jedcrandall.github.com/appleiie
```

Press **Tab** to complete directory names as you type. Paths containing spaces
work without adding quotes at the prompt. The helper creates missing
directories and copies **the contents of `site/`** into that exact directory,
including notes, disks, `.nojekyll`, bundles, workers, and license notices. Read
the displayed destination before choosing overwrite options. All app files go
under that exact directory; no app copies are written into its parent or sibling
directories. It does not create an extra `site/` directory.

Before replacing an existing file, choose **y** for that file, **n** or Enter to
skip it, **a** for yes to all remaining replacements, or **q** to stop. Files
already copied remain if you stop. The final receipt shows the destination and
counts of copied, overwritten, skipped, and removed files.

**Your deployed cheat sheet is protected.** If `notes.md` already exists in the
chosen website directory, it gets a separate **keep / merge / quit** question.
The publisher never gives it the ordinary overwrite option; **yes to all**
cannot bypass this choice. On this upgrade, choose **merge** to add the new
BASIC, CP/M, assembly, Elk Cloner, and artifact-source sections while keeping
your own entries. New subsections are added under matching headings. Existing
section text wins when the incoming prose differs; the helper reports those
conflicts so you can compare the built `site/notes.md` and edit manually later.
Repeated merging does not keep duplicating the added sections.

For revisions to text under an existing heading, such as the 0.6.1 wording and
boot-table updates, compare the incoming `site/notes.md` with your deployed
`notes.md` and incorporate the changes you approve into the deployed file.
Then choose **keep** when publishing to regenerate its matching `notes.json`.
The conservative merge deliberately retains conflicting local prose; it cannot
decide that your existing text should be discarded merely because a new release
phrases it differently.

Choose **keep** to preserve the deployed Markdown exactly. In either case the
helper regenerates the browser's `notes.json` from that chosen Markdown. You
cannot accidentally retain your Markdown while publishing a different generated
cheat sheet over it. An initial copy is made when no deployed `notes.md` exists.

When upgrading an older build, the helper announces obsolete generated Markdown
license notices such as `dist/third-party/z80js-LICENSE.md`. After copying their
UTF-8 `.txt` replacements, it offers to remove those old generated notices.
**a / yes to all** also approves the announced removals. All license text remains
in the replacement and combined notice. Files unrelated to the build are left
in place. To remove a previously published disk, remove its old file from the
website checkout as well as the project; the helper does not delete it.

You can provide the destination directly on later runs:

```bash
python3 publish.py /home/jedi/gitrepos/jedcrandall.github.com/appleiie
```

This is a local file copy. It uses no network connection, does not start a web
server, and does not commit or push Git changes.

For the example above, commit the copied files and push your website repository:

```bash
git -C /home/jedi/gitrepos/jedcrandall.github.com status --short
git -C /home/jedi/gitrepos/jedcrandall.github.com add -A -- appleiie
git -C /home/jedi/gitrepos/jedcrandall.github.com diff --cached --stat
git -C /home/jedi/gitrepos/jedcrandall.github.com commit -m "Update Apple IIe disk lab"
git -C /home/jedi/gitrepos/jedcrandall.github.com push
```

`git add -A -- appleiie` stages the copied files and the removal of legacy
generated license notices within the app directory. Review the staged diff
before committing, especially if the repository already had staged changes.
If your existing Pages setting serves the repository root, the app is under
`appleiie/` on your existing Pages URL. Your current Pages settings can stay as
they are.

## Manual copy alternative

Copy **everything inside `site/`**, including its dotfile, into the directory
where you want the app's `index.html` to live:

```text
index.html
styles.css
launcher.js
dist/                 all bundles, workers, generated chunks and license notices
disks.json            the generated list of hosted disks
your disk images      the files listed by disks.json
notes.json            the cheat sheet's Markdown text in a JSON envelope
notes.md              editable Markdown copy
.nojekyll             for standalone static Pages deployments
LICENSE
README.md
GITHUB-PAGES.md
GITHUB-PAGES.txt
SOFTCARD.md           CP/M setup and hardware details
VALIDATION.md         verification record and limitations
core-selftest.html    optional hardware verification page
docs/                 technical reading guides
examples/             original assembly sources, binaries, and build instructions
Teaching-CPM.po       original nonbootable CP/M data disk for Drive 2
```

Copy an `assets/` directory too if the build produces one. The rule is to copy
the complete generated directory; do not pick individual JavaScript files.

For an upgrade, prefer `publish.py` so your deployed notes can be kept or merged.
A manual file copy has no such protection: retain or manually merge the existing
`notes.md`, and regenerate `notes.json` to match before replacing runtime files.
For an upgrade made by manual copy, remove the old generated
`dist/third-party/z80js-LICENSE.md` only after its new `.txt` replacement has been
copied. Otherwise Jekyll may still attempt to render the old Markdown file. The
publisher above handles this migration with a prompt. Preserve all replacement
and combined license notices.

Do **not** copy the surrounding `site` directory itself unless you want `/site/`
in the final URL. Do not publish the source `src/`, `tools/`, `tests/`,
`node_modules/`, or `.build-cache/`. `dist/` must remain a subdirectory of the
page, because it contains the emulator and format worker.

### Existing `USERNAME.github.io` repository, serving its root

This example places the app at `https://USERNAME.github.io/apple2/` and keeps the
rest of your existing website. Replace the repository path with your checkout's
actual path. Run from the built lab project directory:

```bash
pages_repo="$HOME/path/to/USERNAME.github.io"
pages_subdir="apple2"
mkdir -p "$pages_repo/$pages_subdir"
rsync -av site/ "$pages_repo/$pages_subdir/"
git -C "$pages_repo" status --short
git -C "$pages_repo" add -A -- "$pages_subdir"
git -C "$pages_repo" diff --cached --stat
git -C "$pages_repo" commit -m "Add Apple IIe disk lab"
git -C "$pages_repo" push
```

The trailing slash in `site/` means "copy the contents." `rsync -a` includes the
generated `.nojekyll` file. These commands do not delete unrelated website files
or automatically stage files outside the chosen app directory. Review the staged
diff before committing, particularly if you already had other staged changes.

Your existing Pages branch/source setting can stay as it is. When the published
source is the repository root, the deployed app directory is `apple2/`.

### Existing Pages repository serving `/docs`

Use the same commands, but set this path before copying and staging:

```bash
pages_subdir="docs/apple2"
```

The app will still be at `/apple2/` within that Pages site. The selected
publishing folder (`docs/`) is not part of the public URL.

### Standalone project repository

For a dedicated repository named `apple2-lab`, you can publish from `main` +
`/docs`: set `pages_subdir="docs"` when copying into that repository. In GitHub,
open the repository's **Settings → Pages**, choose **Deploy from a branch**,
select your actual branch and **/docs**, then save. Its URL is normally
`https://USERNAME.github.io/apple2-lab/`.

Alternatively, use a dedicated publishing branch with the generated files at its
root, or an existing GitHub Actions Pages workflow that publishes `site/` as its
artifact. GitHub Pages' branch UI accepts the repository root or `/docs` as the
source folder; it does not offer an arbitrary `/site` folder.

For a standalone site deployed at the publishing root, the generated `.nojekyll`
disables Jekyll and publishes the generated files directly. For an app embedded
inside an existing Jekyll website, leave that website's global configuration
alone and do not add a new `.nojekyll` at the repository root. The app uses
relative URLs, `notes.json`, and UTF-8 `.txt` license notices, so it does not
require you to disable Jekyll for the rest of the site. A `.nojekyll` inside the
app subdirectory does not disable the enclosing site's Jekyll build.

## Verify the live URL

After GitHub finishes its Pages deployment, open your app URL with the trailing
slash, such as `https://USERNAME.github.io/apple2/`. If an older version remains
cached, hard-refresh with Ctrl+Shift+R.

The built-in disks should be visible on the disk shelf, and the rainbow Apple
opens the cheat sheet. Check the browser's Network panel if files fail to load:
`dist/lab.js`, `dist/format_worker.bundle.js`, `disks.json`, `notes.json` and disk
images should return HTTP 200 from the same app directory.

You can also open `/apple2/core-selftest.html` at the corresponding live path to
run the hardware integration check. This is separate from the dependency-free
unit tests; a successful JavaScript bundle alone does not prove disk boot or
CP/M compatibility.

## Later updates

1. Change source, `notes.md`, or the disk collection.
2. Run `python3 build.py` again.
3. Run `python3 publish.py`, choose the website directory, and approve the files
   you want to replace. **a** accepts all remaining replacements for that run.
4. Review, commit, and push the website repository.

You can preview a build locally without publishing it:

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory site
```

Open `http://localhost:8000/`. Closing that local server does not affect the
published GitHub Pages site.

Official GitHub documentation:

- [What is GitHub Pages?](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)
- [Configure a publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- [Create a GitHub Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)
