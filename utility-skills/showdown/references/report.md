# Report

The report is a fighting game you can audit: health bars, rounds and K.O. stamps carry the energy, and every round still shows its evidence, rationale and winner. When it is fun but unverifiable, it has failed.

Build it from the bundled template: [`assets/report-template.html`](../assets/report-template.html) is the arcade-cabinet house style, and [`scripts/build-report.py`](../scripts/build-report.py) fills it from the showdown's data. Scores, winners, damage, ship picks, plant coverage and citations are copied from the JSON, never retyped; you write only the prose and choose the evidence. The template stages two contenders, P1 and P2. With more contenders, run pairwise bouts and give each pair its own report.

## Showdown folder

```text
<showdown>/
├── showdown.json                  the card: prose, contenders, stages, rounds, evidence choices
├── map.json                       the sealed label map (see Judging)
├── rulings.json                   the rule judge's output
├── verdicts/verdict-<stage>-<judge>.json
└── shots/ …                       captures referenced by showdown.json
```

Run `python3 scripts/build-report.py <showdown> [out.html]`. It embeds fonts, screenshots (downscaled with Pillow or `sips` when available) and the text of linked evidence, fails on any unfilled placeholder and warns about links with no file. Rebuild after changing linked evidence. Evidence links are relative to the showdown folder, so keep `out.html` there.

## Evidence viewer

Links in the report's prose open inside the page: built pages in a frame with a Desktop / 390px switch, notes and verdicts as text, images in the screenshot dialog. They stay ordinary links, so Cmd-click, Ctrl-click and middle-click open a tab. Link every built page, the contenders' `NOTES.md`, and the verdicts from `evidence_locker`. Start a list item with its group and a colon ("Landing: " before two contender links) and the viewer titles each file with it: "Landing: Impeccable".

Opened by double-click, the browser isolates a built page from the report: Escape closes the viewer only while focus is outside that page. Over HTTP it always closes.

## `showdown.json`

Inline prose accepts backtick code, double-asterisk bold and ordinary Markdown links.

| Field | Content |
| --- | --- |
| `title`, `description`, `event`, `lede`, `footer` | Page title, meta description, the line above the versus title, the intro paragraph and the closing note |
| `contenders` | Exactly two, in P1/P2 order: `id` (matches map and rulings), `name`, optional `short`, `color` and `deep` (bar and shadow tones), and `facts` as `[label, text]` rows: version, lineage with bundled sources named by their true origin, scope |
| `judges` | Display label per judge id, with model family |
| `stages` | `id`, `name`, and `split`: bullets on what changed on this stage and which rule decided it |
| `rounds` | In order: `key` (matches verdicts and rulings), `title`, `question`, optional `ko` line for a decisive moment |
| `headline` | Result-up-front bullets, one per stage, plus a pointer to the caveats |
| `methodIntro`, `pipeline`, `taskRationale` | Tale of the tape; `pipeline` defaults to the six Showdown steps |
| `stageShots` | Seed screenshots with planted-defect counts in their captions |
| `evidence` | Per round key: `shots` (`src`, `caption`, `alt`, owning `contender`), `facts` with `file:line` pointers, optional `metrics` rows (`label` plus one value per contender id, written seed → output) |
| `refusalProbes` | Per probe: `id`, `title`, `request`, `walkover` (contender id or omitted for no contest), `result`, and `entries` per contender id with `status` (`declined` or `built`), `note`, `quote` and `shots` |
| `refusalSummary`, `caveats`, `evidence_locker`, `evidenceIntro` | Closing sections; `caveats` and `evidence_locker` are groups of `title` + `items` |

Health starts at 100 and each round deals `(10 − the contender's mean blind score across judge × stage cells) × damageFactor` (default 3). A high-confidence win stamps `K.O.`, any other win `WIN`, a draw `DRAW`; a refusal probe stamps `W/O`.

## Sections the template renders

1. HUD: sticky health bars that drain as each round scrolls into view, and a round counter.
2. Title card per contender, and the result up front: tallies computed from the rulings and verdicts, then the headline bullets.
3. Tale of the tape: pipeline, why these tasks, and the stages.
4. One section per round: evidence, judge rationale with each contender's cited rules, instruction depth and the variance note, then the stamp, per-stage split and damage.
5. Refusal probes as bonus stages outside the tally.
6. Final scorecard: remaining health, rounds × stages × combined × confidence × depth, and plant coverage per judge.
7. Stage split, where each refuses to fight, caveats, evidence locker.

Caveats always cover: sample size per cell; who wrote the seeds and plants; home advantage (context files in one contender's format); the non-interactive penalty on ask-first contenders; stand-ins rather than the real product; judge leniency and how splits were resolved; model families of contenders, judges and auditors; how far the blinding held; the weighting; checks that never ran.

## Style

The template's look is the default. When the subject calls for a different costume and `html-ui` is installed, restyle the template's tokens and faces with its Artifact mode while keeping the sections above. A contender never designs the report about its own fight. Bundled fonts are under the SIL Open Font License (`licenses/`).

## Verify

In a browser, at desktop and 390px:

- zero axe violations with the viewer closed and open, and no horizontal overflow;
- a built page and a text file from the evidence locker open in the viewer; at desktop, the page shows both widths;
- Escape closes the viewer and focus returns to the link; the screenshot dialog does the same;
- reduced motion leaves the bars static and the stamps visible;
- every evidence link resolves.

Check the report the way its reader will open it: over `file://` for a local file, from the packaged folder over a local server for an artifact.

## Deliver

Ask "local file or Claude artifact?" unless the user already said. Reports can carry private project content, so publishing anywhere waits for that choice.

**Local file.** Under the repository's research convention (for example `docs/research/<slug>/index.html`, evidence alongside) or in a scratch folder outside a repository, uncommitted unless the user asks.

**Claude artifact.** Starts private to its owner, who decides whether to share it. Package it first:

```sh
python3 scripts/package-report.py <showdown> <new-folder> > files.json
```

The package holds the report, the files it links to and everything those pages load, with `.md` renamed to `.txt` and local paths and the username replaced. The script leaves the showdown folder unchanged and stops, writing nothing, on a missing link target, a package over the artifact limits, or a path it cannot scrub. Read what it reports on stderr:

- *Scrubbed* lists every replacement; confirm none changed the meaning of the evidence.
- *Equally broken in the original pages* is a contender's own defect; leave it.
- *Loaded from other sites* may not render in an artifact; open those pages from the package and disclose what is missing.

It cannot recognise names, emails, client data or text inside screenshots, so read the packaged files for those before publishing. Then pass `files.json`'s `files` to the artifact publisher.

**Public host** such as `tot`. The page is public, so it needs the user's explicit request for that host and follows the publisher's own consent rules. For a single-file publisher, publish a copy: turn evidence links into plain paths, clear local paths from the embedded evidence text, and lower `imageWidth` and `imageQuality` in `showdown.json` until the page fits the host's limit (`tot` rejected about 1.6 MB and accepted about 960 KB).
