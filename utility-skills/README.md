# Utility skills

Optional authored skills and source compositions for use beyond Atlas’s core workflows. These packages are separate from `skills/` and are not included in the shared stack.

| Skill | Purpose | Invocation |
| --- | --- | --- |
| [Challenge](challenge/SKILL.md) | Test an assessment with independent reviewers, executable evidence where possible, supported objections and explicit unknowns | Manual |
| [Showdown](showdown/SKILL.md) | Benchmark contenders head-to-head on identical briefs with blind judges and a fighting-game report | Manual |
| [Scout](scout/SKILL.md) | A short first analysis of a ticket: what it asks, what the code does today and what a change touches | Manual |
| [Crew](crew/SKILL.md) | A coordinator for software or creative projects that staffs worker chats, keeps a shared board and routes work through standing verifiers, while you steer it through the coordinator | Manual |
| [Ticket Graph](ticket-graph/SKILL.md) | Implement dependency-linked tickets in parallel on one integration branch, through review and CI to a PR ready to merge | Manual |
| [Delete Comment](delete-comment/SKILL.md) | Classify every code comment, delete or move each one, and ratchet a lint ban on new comments | Manual |
| [Snap Out of It](snap-out-of-it/SKILL.md) | A candid second opinion and friendly wake-up call for overthinking or overengineering | Manual |
| [Catch Up](catch-up/SKILL.md) | Catch up on a chat’s work and the calls waiting on you; on an old thread, check whether the work is still needed | Automatic |
| [Writing for Humans](writing-for-humans/SKILL.md) | Write, revise or critique prose for meaning, voice and reader experience | Manual |
| [Skill Source Composition](skill-source-composition/SKILL.md) | Carry, adapt and combine upstream material with provenance, integrity checks and reviewed updates | Manual |

Install with Skills CLI:

```sh
npx skills add https://github.com/logbookfordevs/atlas-skills --skill challenge
```

The remote command requires this package to be published on `main`. To try it from a checkout containing the package:

```sh
npx skills add ./utility-skills/challenge
```

For example: “Use skill-source-composition to bring these upstream skills into this project, preserving our adaptations and making updates reviewable.”

Skill Source Composition is a portable methodology reference. It does not require an Atlas checkout, install Atlas’s build scripts or create an upstream watcher merely by being invoked. Atlas’s own implementation is documented in [Skill maintenance](../docs/authoring/source-composition.md) and [Upstream updates](../docs/authoring/upstream-updates.md).

Challenge carries patched sources from [Pstack Interrogate](https://github.com/backnotprop/pstack/tree/main/skills/interrogate), [Theo Browne’s Council](https://github.com/t3dotgg/tstack/tree/main/skills/council) and [Addy Osmani’s Doubt-Driven Development](https://github.com/addyosmani/agent-skills/tree/main/skills/doubt-driven-development). Each retains its pinned original, MIT license, replayable patch and source receipt. Team Up is required for selected Arena phases; it remains a separately installed Core package. Challenge does not require the three upstream skills to be installed separately.

For example: “Use challenge on our conclusion that this is a one-day fix. What evidence or omitted work could change that estimate?” Snap Out of It instead asks whether we are making the problem harder than it needs to be. Its previous name was Reality Check.

Showdown runs on Team Up's Swarm: coverage for the contender audit and a race for contender runs, ranked by its own blind judges. It adds its own rubric, rule judge and report. It audits every contender's instruction files before scoring, and keeps refusals by design out of the round tally. For example: “Use showdown to benchmark these two design skills on our app's landing page and settings screen.”

Registered utility compositions use the same builder, source watcher and reviewed-adoption pipeline as Core and creative packages. Standalone Skill Source Composition remains an independently authored package without a generated receipt. Directory grouping does not remove provenance or update coverage. Existing personal installations are not changed by this repository reorganization.

Crew follows the publicly documented design of [Google Antigravity's `/swarm`](https://antigravity.google/docs/swarm): a coordinator, named workers, a shared board and standing verifiers. Antigravity's implementation is closed source; Crew is written from the documentation, with members as separately steerable chats. Team Up's Swarm remains the one-round fan-out that returns a report.

Ticket Graph carries a patched [Matt Pocock Implement Spec](https://github.com/mattpocock/skills/tree/main/skills/engineering/implement-spec) with its pinned original, MIT license, replayable patch and source receipt. It replaces Matt's tracker setup, `tdd` and `code-review` with local or tracker tickets, Engineering Principles and Atlas Review, and runs its own PR and CI delivery. Use it for a ticket graph you hand off; use Crew for work you steer as it goes, and Implement for one task.

Catch Up carries patched [Pstack Ketchup](https://github.com/backnotprop/pstack/tree/main/skills/ketchup) with its bundled [Bro](https://github.com/backnotprop/pstack/tree/main/skills/bro) voice, and a patched [Theo Browne’s Catch Up](https://github.com/t3dotgg/tstack/tree/main/skills/catch-up) for checking whether an old thread’s work is still needed. Each retains its pinned original, MIT license and source receipt. Unlike the tstack original, it stays read-only: closing, rebasing, pushing and cleanup come back as calls for you to make. It previously lived in Atlas Explain.
