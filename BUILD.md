# हिंदी संस्करण का निर्माण / Building the Hindi edition

यह निर्देश वर्तमान हिंदी स्रोत से पूर्ण पाठ, जाँच-पाठ और दो स्वतंत्र उदाहरण तैयार करने के लिए है। पहले मूल TeX निर्माण पूरा करें; उसके बाद वितरण के PDF के लिए लिंक-क्षेत्र की जाँच और रूपांतरण करें।

Use the accepted English OpenLogic source at
`a699128f273f258ed289b7219c29db3a037c4877`, with this edition placed at
`OpenLogic/locale/hi`. Start commands in `locale/hi` unless a different working
directory is stated. The source entry points are the root drivers, `include/`,
and `content/`. Keep the current root style files, including
`olp-hi-debug-candidate-v6.sty`, when making a separate build copy. The material
under `edition/previous-drivers/` retains earlier drivers and their historical
instructions; it is not the current build entry point.

The four named targets in this guide are `complete`, `debug`, `sets`, and
`basics`. The complete reader includes all 722 registered units. The debug
driver is a diagnostic target and chooses its own contents. The Makefile's
generic `everything` target discovers additional standalone source files; that
discovery does not give those files the verification status of these four
named targets.

## Dependencies and fonts

Use Python 3.11 or later, `latexmk`, XeLaTeX, `xdvipdfmx`, and BibTeX. Install a
TeX Live environment containing `memoir`, `subfiles`, `fontspec`, Babel with
English and Hindi support, `gitinfo2`, `mathpazo`, TeX Gyre fonts, and the
packages required by the accepted English `sty/open-logic.sty`. These include
the AMS packages, `extarrows`, `mathdots`, `isomath`, `natbib`, TikZ,
`tikzscale`, `adjustbox`, `bussproofs`, `prooftrees`, `ntheorem`, `thmtools`,
`cleveref`, and their dependencies. Keep the accepted English `sty/`, `bib/`,
and asset directories available through the source tree's relative paths.
The exact executable, package, and font hashes of a particular release build
belong to that build's records; installing a different TeX release does not
establish byte-identical reproduction.

The actual selections in
[`open-logic-layout-preamble.tex`](open-logic-layout-preamble.tex) are TeX Gyre
Pagella for Latin serif, TeX Gyre Heros for Latin sans serif, and TeX Gyre Cursor
for Latin monospaced text. Hindi uses the two supplied Open Logic Devanagari
Serif files for all three text families. The preamble selects those files by
relative filename and requests Devanagari shaping. It uses the regular or bold
face with `FakeSlant=.15` for the corresponding italic shape. The complete
driver also selects `mathpazo` for mathematics.

| Supplied Hindi font | SHA-256 |
| --- | --- |
| `fonts/OLPDevanagariSerif-Regular.ttf` | `563f00c8fccb04451825132119eadd66bac41ba9f0d5a193c6de46272b77ef93` |
| `fonts/OLPDevanagariSerif-Bold.ttf` | `bebc970a4ae723676ecebb75de30bdb5cd44c3eda7dc8ac244feaaf2afecca43` |

The family name recorded in these font files is `Open Logic Devanagari Serif`.
Their supplied derivation description is
[`fonts/FONT_DERIVATION.md`](fonts/FONT_DERIVATION.md). Rendering the edition
uses the supplied font bytes and does not require regenerating them. Preserve
[`fonts/NOTO-LICENSE.txt`](fonts/NOTO-LICENSE.txt) and
[`fonts/OFL.txt`](fonts/OFL.txt) exactly. Their SHA-256 digests are respectively
`e32f96f41ac0716274169461d2685b9ea70bf3de8bfe846d063063e71e03de99`
and `a216f6f8d85c7228093e0ee5e258d9d377e6671f68acb4db1930b29583d0f331`.

The release-reader conversion additionally needs the exact Python package
versions in
[`tools/requirements-release-reader.txt`](tools/requirements-release-reader.txt):
PyMuPDF 1.26.6, pypdf 6.21.4, and fonttools 4.61.1. Install them in the Python
environment used to run the converter:

```sh
python3 -m pip install -r tools/requirements-release-reader.txt
```

The converter checks the installed versions before running. It uses the same
TeX installation, font lookup environment, and `xdvipdfmx` as the native build.
If a particular `xdvipdfmx` executable is selected through `OLP_XDVIPDFMX`,
keep that selection consistent with the recorded build. Run Python without
`-O` or `PYTHONOPTIMIZE`: the supplied helper assertions are required checks.

## Coverage and source revision

The root `latexmkrc` runs the coverage preflight when it can see the expected
English tree. To run it explicitly, including before a standalone build:

```sh
python3 -B tools/update_coverage.py --upstream ../..
```

This regenerates the coverage inventory and TeX dispatch information from the
current editable sources. A complete build can subsequently be audited using
the actual inclusion and recorder outputs:

```sh
python3 -B tools/update_coverage.py --upstream ../.. --audit open-logic-complete-hi
```

The audit must report `PASS`, with all 722 units completed. Merely finding a
source filename in the recorder is insufficient; the coverage adapter also
checks the recorded heading events.

Both root covers use `\gitDescribe`, `\gitBranch`, and `\gitAuthorDate` through
`gitinfo2`. A checkout with its appropriate `gitinfo2` metadata can supply
these values normally. The supplied history-free English snapshot records
the accepted hash, branch `master`, and author date `2026-12-04`; it does not
provide the tag history needed to reconstruct a tag-based `git describe`.
The archive build therefore uses the honest description fallback `a699128f`.
It does not invent a release tag, a Hindi commit, or a current build date.

For a separate, history-free build copy, create the following metadata in
`locale/hi`. The command refuses to replace different existing metadata. If
`.git` is a worktree pointer file, use an ordinary build copy instead of
replacing that file.

```sh
python3 - <<'PY'
from pathlib import Path

values = (
    ('AbbrevHash', 'a699128f'),
    ('Hash', 'a699128f273f258ed289b7219c29db3a037c4877'),
    ('AuthorDate', '2026-12-04'),
    ('Describe', 'a699128f'),
    ('Branch', 'master'),
)
data = ''.join('\\def\\git' + name + '{' + value + '}\n' for name, value in values)
path = Path('.git/gitHeadInfo.gin')
path.parent.mkdir(exist_ok=True)
if path.exists() and path.read_text(encoding='utf-8') != data:
    raise SystemExit('Existing revision metadata differs; use a separate build copy.')
path.write_text(data, encoding='utf-8')
PY
```

These five definitions describe the accepted English reference used by the
archive build. Keep the Hindi edition's own synchronization and proposed
correction records alongside it. The resulting cover reports the reference
revision and its author date, while the build records identify the actual
Hindi input bytes.

## Native TeX builds

At the edition root:

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error open-logic-complete
latexmk -xelatex -interaction=nonstopmode -halt-on-error open-logic-debug
```

For the two standalone examples, start in their content directory:

```sh
cd content/sets-functions-relations/sets
latexmk -xelatex -interaction=nonstopmode -halt-on-error sets
latexmk -xelatex -interaction=nonstopmode -halt-on-error basics
```

Each `latexmkrc` keeps the source basename and adds `-hi` to the output job
name. The explicit engine option is necessary for commands started in a
content subdirectory, whose local configuration specifies the name suffix.

| Target | Working directory relative to `locale/hi` | Native output |
| --- | --- | --- |
| `complete` | `.` | `open-logic-complete-hi.pdf` |
| `debug` | `.` | `open-logic-debug-hi.pdf` |
| `sets` | `content/sets-functions-relations/sets` | `sets-hi.pdf` |
| `basics` | `content/sets-functions-relations/sets` | `basics-hi.pdf` |

These commands produce the native PDFs. A release reader additionally uses
the checked link conversion described below. The native build's final log
must converge without TeX errors, missing glyphs, undefined references or
citations, duplicate labels, pending rerun requests, or overfull boxes larger
than 2 pt. Retain the final log, recorder, bibliography log when generated,
and coverage output with the exact source and output hashes. Smaller box
warnings still require examination of their corresponding pages.

## The six supplied link helpers

[`tools/release_reader.py`](tools/release_reader.py) prepares and runs six
MIT-licensed helper sources. The supplied English archive contains them under
`locale/pnb/tools/`. That directory was an **untracked addition in the supplied
snapshot**: a fresh checkout of the accepted English commit alone is not
enough to obtain it. The helper files remain shared inputs and are not copied
into this edition merely to duplicate them.

The required filenames and their exact source and prepared digests are listed
in
[`tools/reader-release-helper-pins.tsv`](tools/reader-release-helper-pins.tsv).
The `upstream_sha256` column identifies the supplied helper source bytes; it
does not assert that those bytes were tracked at the accepted English commit.
Provide all six files from the supplied helper snapshot. If they are kept
elsewhere, pass their containing directory through `--helper-source`.
Without that option the wrapper looks in `UPSTREAM/locale/pnb/tools`.

| Helper | Function |
| --- | --- |
| `olp_xdv_links.py` | Conversion entry point and link-check certificate |
| `olp_link_xdv.py` | XDV annotation identities and temporary markers |
| `olp_link_pdf.py` | PDF parsing and exact font/glyph support |
| `olp_link_geometry.py` | Glyph paths, transforms, and bounds |
| `olp_link_curves.py` | Curve and foreign-ink intersection checks |
| `olp_link_rectangles.py` | Glyph ownership, link rectangles, and page-worker checks |

Before conversion, the wrapper verifies every source digest. It then applies
the same limited helper adaptations used by the build adapter: cubic-curve
handling, PDF `Tm` text transforms, and concurrent 32-page glyph workers.
The `complete` and `debug` targets use the recorded longer-lived, bounded
geometry cache; `sets` and `basics` use the short mode. All six resulting
files must match the prepared digests for the selected mode. The geometry
checks derive their bounds from the actual document and fonts. This wrapper
contains no Chinese bookmark-title table and makes no Hindi title or page
layout substitutions.

### Hindi glyph-enclosure refinement

तिरछे अक्षर के पूरे आयताकार घेरे का खाली कोना कभी-कभी पास के विराम-चिह्न
को समेट लेता है। ऐसे विफल घेरे को हिंदी रूपांतरक छोटे आयतों में बाँटता है।
हर बचा हुआ आयत दूसरे अक्षर की स्याही से अलग होना चाहिए; कोई आयत तभी हटता
है जब मूल अक्षर की स्याही से उसका पूर्णतः खाली होना सिद्ध हो। अनिर्णीत
स्थिति में रूपांतरण विफल ही रहता है। मूल अक्षर की सारी स्याही को ढकने और
दूसरे अक्षर की स्याही से अलग रखने की दोनों शर्तें बनी रहती हैं।

Hindi preparation includes one additional fallback when an individual linked
glyph's complete bounding rectangle fails the existing foreign-ink test.
It partitions that rectangle into closed cells on the existing 0.001-point
coordinate grid. Every parent is exactly divided between its two children.
A retained cell must pass the original exact contour-separation and
zero-winding test against each potentially intersecting foreign glyph. A
discarded cell must pass that same test against the owned glyph, proving its
entire closed area empty of owned ink. Consequently, the retained cells
together cover all owned ink while excluding foreign ink. An undecided cell
remains a conversion failure, including when it is too small to divide on
the grid. The original contour, winding and foreign-separation predicates
are unchanged.

The normal certificate records the complete partition, every empty-cell
relation and every retained-cell relation. A refined annotation's
`every_owned_glyph_enclosure_contained` field is false because a single cell
does not contain the whole glyph bounding rectangle. Its
`every_owned_ink_partition_cell_contained` field and partition/cell identifiers
bind it to the complete coverage proof. The wrapper checks the exact tiling
and the correspondence between retained cells and actual link rectangles.
Unrefined glyph rectangles retain their original enclosure check. Both
short- and long-mode `installed_sha256` values in the helper pin table include
this Hindi adaptation. Page streams, native glyph positions, original link
actions, and the required pixel/text comparisons remain governed by the
existing converter checks.

Check both helper modes and the dependency versions without invoking TeX or
converting a PDF:

```sh
python3 -B tools/release_reader.py --upstream ../.. --target complete --check-helpers
python3 -B tools/release_reader.py --upstream ../.. --target sets --check-helpers
```

For helpers outside the expected location, add, for example,
`--helper-source ../../shared-link-helpers`, where that directory contains the
six exact input files. A missing file or digest mismatch stops the conversion.

## Release-reader conversion

Generate a converged XDV with the native engine before running the converter.
At the edition root, a complete-reader run is:

```sh
latexmk -xelatex -g -e '$max_repeat = 10;' -pdf- -xdv -recorder -interaction=nonstopmode -halt-on-error open-logic-complete
python3 -B tools/release_reader.py --upstream ../.. --target complete --xdv open-logic-complete-hi.xdv --output open-logic-complete-hi.pdf
```

The `-xdv` command retains the intermediate XDV and lets `latexmk` perform
the required engine and bibliography passes. The next command converts that
same XDV, verifies the link relations, and installs the resulting PDF only
after the checks pass. The wrapper runs the conversion from the XDV's own
directory so that relative font and asset locations retain their native build
context. Replacing `complete` with `debug` in the target and
driver names builds the diagnostic reader.

For standalone XDVs, run the equivalent `latexmk` commands from the content
directory, then return to the edition root for conversion:

```sh
cd content/sets-functions-relations/sets
latexmk -xelatex -g -e '$max_repeat = 10;' -pdf- -xdv -recorder -interaction=nonstopmode -halt-on-error sets
latexmk -xelatex -g -e '$max_repeat = 10;' -pdf- -xdv -recorder -interaction=nonstopmode -halt-on-error basics
cd ../../..
python3 -B tools/release_reader.py --upstream ../.. --target sets --xdv content/sets-functions-relations/sets/sets-hi.xdv --output content/sets-functions-relations/sets/sets-hi.pdf
python3 -B tools/release_reader.py --upstream ../.. --target basics --xdv content/sets-functions-relations/sets/basics-hi.xdv --output content/sets-functions-relations/sets/basics-hi.pdf
```

The converter checks that the temporary marked conversion preserves page
pixels, text and text traces, and existing link records. It computes glyph
ownership for link areas, requires all linked glyph ink to be covered without
unresolved foreign ink, and verifies the final link-rectangle changes against
the page and annotation relations. Original page streams are preserved.
The wrapper also verifies the actual XDV and final PDF hashes, all six helper
hashes, dependency versions, and complete page sequences in the certificate.
It applies no subsequent bookmark-title edit.

The certificate is written beside the PDF with suffix `.olp-links.json.gz`.
Its `status` must be `pass` and its `final_pdf_sha256` must match the actual
PDF. `--workers` controls concurrent glyph workers and defaults to three;
use `--workers 1` if memory is limited. Add `--keep-worker-evidence` to retain
the per-chunk proof files alongside the output. Without that option the
temporary worker directory is removed after the checked PDF and complete
certificate have been copied to their requested locations.

## Verification scope

Helper preparation checks only program and dependency identities. A passing
link certificate checks the relations implemented by the converter. Neither
is a claim that the resulting Hindi pages have been visually inspected.
The complete PDF still needs its coverage audit, final TeX and font checks,
page health checks, examination of every required complete-reader page and
standalone page, the specified debug samples, and all warning or suspect
pages. Record observations against the hash of the PDF actually viewed.
This guide describes the procedure and does not predeclare those checks as
completed.

Exact release checksums apply to the packaged build. Dates, PDF identifiers,
font-subset identifiers, or tool versions can change regenerated PDF bytes;
record them and inspect the corresponding page and object relations instead
of treating a different checksum alone as proof of a content change.

New build documentation: CC BY 4.0. New release wrapper: MIT. Prepared by
GPT-6 Astra (ChatGPT Pro mode); no human expert review is claimed. The original
textbook, translation, software, and font notices remain applicable.
