---
name: pe-verify
description: "Verify implemented behavior or run project QA with reproducible evidence and a rendered report. Use for feature verification, smoke or regression checks, and release QA. Product code stays read-only; implementation fixes belong to the selected executor and quality judgment to Atlas Review."
disable-model-invocation: false
license: Apache-2.0
metadata:
  short-description: Verify behavior and hand off inspectable evidence.
---

# Behavior verification

Proof that behavior works. The report contract, QA-list conventions and capture
method are sibling references — load what the run needs. Package-root paths below
are relative to the Atlas Verify installation, not this reference file.

## Contract (feature and list reports)

- **Read-only toward product code.** A failed check is reported, never fixed here; return
  it to the selected implementation executor. The only repo write this skill ever makes is the
  user's QA list, and only when the user asks to seed or edit it.
- **Everything a run produces lands in a temp folder**: `atlas-verify/<repo>/<YYYY-MM-DD-HHMM>/`
  under the system temp directory (`$TMPDIR`, else `/tmp`) — JSON, HTML, recordings,
  screenshots. Never inside the repo, never committed. Copy
  `report.json` into `.product/runs/` only on an explicit request.
- **One JSON file is the deliverable.** Never write HTML. This skill's
  `scripts/render-report.py` turns `report.json` into `report.html` beside it; validate
  first, render, then open it (`--open`) and print the path. The contract is
  `references/report-schema.md`.
- **Evidence or it is not a finding.** Every fail and flag carries a `file:line`, a
  recording timestamp, or the command that showed it.
- **A missing browser skips, never blocks.** The orchestrator checks for a browser once,
  in Scope, and may offer the install there; workers never prompt. Browser items without
  a browser report `skipped` with the reason; code items still run.

## Modes

| Mode | When | Load |
| --- | --- | --- |
| **feature** | "Verify this", "create a verification for X", or verification selected after a build. The checks come from the change and the conversation: what was built, what the user said it must do, what it must not break. | [Report contract](report-schema.md), [Evidence](evidence.md) |
| **list** | "Run the QA list", "release check", "QA". Use the user's selected list or the repository's QA-list convention; one report item per list entry, every entry present. | [QA list](qa-list.md), [Report contract](report-schema.md), [Evidence](evidence.md) |

A list run is **selective** or **all**, and the report says which (`selection` is
required for list runs). Selective: the agent chooses the entries the change set can
affect, names the basis (`selection_basis`), and reports every other entry as
`not-run` with its reason. All: every entry runs. Precedence: "all", "everything",
"every check" from the user → all; otherwise a named change set ("against this PR",
"since v0.17") → selective; otherwise → all. Say which in the chat report, and switch
when asked. An entry is never left out of the report.

A feature run is one item: the feature, with its checks as checkpoints (browser) and
findings (code), and one verdict. When the derived checks need separate verdicts —
three independent behaviors, each able to fail on its own — run a list-mode report
with `list_source: null` and the feature as the title.

## Classify every check

Decide per item, at run time. A list entry may carry a hint ("— browser"); most do not.

- **code** — read, trace, run tests or commands; no browser. "Bun is still pinned to
  1.3.x", "no config-breaking changes in this release", "the install script still
  targets both paths".
- **browser** — the selected browser driver exercises the product and records it. "Annotating HTML works
  headlessly", "every toolbar button is present", "the diff loads on a 2MB file".
- **mixed** — both: a behavior in the browser plus the code path behind it.

In feature mode and when selecting, bias is liberal: run any check the change can
plausibly affect. `skipped` means the check could not be run after Scope: no browser,
or access or data the user could not provide or declined; its `summary` says which.
Choosing not to run an entry is `not-run`, which exists only in selective runs.

## Orchestrate with what exists

Use existing project instructions and harnesses. When a project-local verifier supplies
driving knowledge, follow [Project verifiers](project-verifiers.md) for scope, session
ownership and coverage mapping; its feature map is not automatically a QA list.

Use the running harness as it is: parallel subagents when they exist, a cheaper model
for quick code checks and a stronger one for browser or multi-step checks where the
choice exists, sequential execution when nothing else is available. Never require a
specific harness, model, or workflow engine. Each worker returns its item as a JSON
fragment shaped by the contract; the orchestrator assembles `report.json`, sets
`checked_by` on each item, validates, renders.

## Steps

1. **Scope.** Name the mode, the target (a feature, or the list and its path), the
   commit, and how the product will be reached (local server, built artifact, CLI).
   Check the available browser driver once, following [Evidence](evidence.md).
   When none is available, offer installation and continue code checks; without an
   available browser, browser items report `skipped` with the reason.
   For browser items, list what reaching the behavior needs: environment, account and
   sign-in route, test data, and any writes or messages a check would cause. Obtain
   what the user's or project's instructions provide; ask for the rest, with consent
   for those side effects, in one question before running. Prefer the local
   environment or one the user named, and data the run creates.
2. **Classify** each check as above.
3. **Run.** Browser items per `references/evidence.md`: a recording, three to six
   checkpoints with stills, one-line narration each. Code items: the command or the
   trace, captured as evidence.
4. **Assemble** `report.json` in the run folder, then, with `<skill>` as the Atlas Verify
   package root (the parent of this reference directory) and `<run>` as the run folder:
   `python3 <skill>/scripts/validate-report.py <run>/report.json` — fix every listed
   problem — then `python3 <skill>/scripts/render-report.py <run>/report.json --open`.
5. **Report in chat:** the path, the selection and its basis for list runs, counts by
   status, and one line per fail or flag. Return failures with their evidence to the
   selected executor, or to the user when this is a standalone verification.
   When skipped items carry the behavior the request is about, lead with that: the
   behavior is unverified, and name what would unblock it.

## Handoffs

Fixes belong to the selected implementation executor. Product, interface and fidelity
judgment belong to **atlas-review**, using the supplied reference or approved direction.
Document verified behavior through the user's selected documentation workflow when requested.
