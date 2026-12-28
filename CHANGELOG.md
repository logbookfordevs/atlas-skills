# Changelog

## Unreleased

- Let Implement use Team Up when independent parts are worth running in parallel or a part would benefit from fresh context, with the main agent integrating and verifying the result. Team Up now also loads before delegation an agent starts on its own initiative.
- Give Team Up a starting point for image generation in Codex: Terra low for settled prompts, Sol low for open briefs, and Astra only when the art direction is the hard part, since a separate image model renders. Shorten its selection policy by removing repeated rules and benchmark notes, and state that behavior-tracing review on Terra starts at high.
- Show a real showdown on the website’s Showdown reference: Impeccable vs Taste 2.6, with a preview of the report and a link to it.
- Confirm a bug's impact before fixing it: Fix Root Causes traces the fault forward to an effect someone sees or could hit and stops when there is none, and Crew writes that effect into each bug ticket or worker brief.
- Showdown reports open their evidence in the page: built pages at desktop or 390px, notes and verdicts as text, also when the report is opened by double-click. A new `package-report.py` prepares a report and its evidence as a Claude artifact, scrubbing local paths and the username, and the skill asks whether to deliver a local file or an artifact.
- Move Catch Up out of Atlas Explain into the optional `catch-up` utility, which loads on its own when you ask to catch up. For an older thread it first checks whether the work is still needed, adapted read-only from Theo Browne’s tstack Catch Up: closing, rebasing and cleanup come back as calls for you.
- Retire Tracking Implementation and Atlas Setup. Implement owns delivery through Atlas Review; skills from other authors are listed on the website under Recommended skills beyond Atlas, with AFK managing them alongside the Core. Remove the Show Me and Show Me Your Work sources that only Tracking used, and redirect the old Tracking reference to Implement.
- Add a Start now prompt to the website overview: the agent asks where to install, installs the Atlas Core skills with Skills CLI, then explains what Atlas helps with.
- Mark Animated-Driven Frontend as beta on the website and in the README.
- Rename Atlas Verifiers' modes by what they produce: App Driver (formerly Create and Maintain) and Property Check (formerly Formal Create and Formal Maintain). Each mode now creates or refreshes its asset based on what the project already holds.
- Retire Atlas Debug. Matt Pocock’s Diagnosing Bugs installs directly in the shared stack, and Scout uses it for bug tickets without a lead.

- Restore April Zhu’s original description for Playable; its only adaptation is manual-only invocation.
- Add Pasquale Vitiello’s Plotter as Atlas Figures’ eighth treatment: flat blueprint illustrations as editable SVG, with its catalogue, foundation, checks and motion workflow. Track it through the reviewed Git pipeline, keep its MIT license, notice and Cal Sans font license, and patch only the references to the renamed method file.
- Show Atlas Figures treatments before you choose: the menu displays a still sample of each treatment, captured from its author’s bundled examples, and a gallery page collects them when asked. Teardown, which ships no example, gets an Atlas-drawn game-console teardown as its sample and live viewer.
- Make Atlas skills rely on each other instead of carrying copies: each method has one owning package, and consumers name it and declare a dependency. Copies remain only where the owner is manual-only. State the rule in the README and maintenance guide.
- Add Emil Kowalski’s Choreograph to Atlas Motion as its Choreograph mode, owning the relationships between animations that move together while Animate owns each single animation.
- Retire Atlas Craft. Atlas Review owns the six better-* interface domains as review criteria; interface refinement and construction use Impeccable, which joins the stack and supplies Atlas Figures' Teardown design guidance. Jakub Krehel's State Machine and Emil Kowalski's Mobile Native install independently. Redirect the old website reference to Atlas Review.

## 1.4.0

- Add Minicharts as Atlas Figures’ seventh treatment, preserving April Zhu’s chart workflow, engine, 54 examples and build/check tools. Keep the MIT license and notices, fingerprint the supplied ZIP, patch only the README filename pointer, and track future downloads as manual review.
- Retire Static and the old code-only Adversarial method from Atlas Review. Let Review own method selection while Tracking records the review gate and evidence. Challenge provides the separate broader assessment workflow.
- Rename Atlas Implement to Engineering Principles and import Leonardo’s Implement workflow with an All Tickets coordination mode. Preserve the supplied task-delivery instructions apart from the renamed methods reference and the new coordinator handoff. Redirect the old website reference to Engineering Principles.
- Add the manually invoked Challenge composition from Pstack Interrogate, Theo Browne’s Council and Addy Osmani’s Doubt-Driven Development. Use selected Team Up Arena phases, scope-based reviewer counts, runnable evidence where possible and explicit supported objections and unknowns.
- Rename Reality Check to Snap Out of It and move it and Writing for Humans into optional Utility Skills alongside Challenge and Skill Source Composition. Preserve the existing reviewer brief and writing workflow; utilities install separately from Core. Redirect the old Reality Check website reference.
- Support generated utility packages and reviewed upstream adoption with the same provenance and integrity checks as Core and creative packages. Expose required and optional Atlas-owned dependencies through Setup even for independently installed Core packages and optional utilities.
- Let callers reuse selected Arena phases without entering its full candidate competition. Shorten shared teammate selection to connected prose and update the model/effort ladders from the user-selected Slopalytics coding cost/intelligence frontier, including GPT-6.1 Terra.
- Refresh stack selections, dependency records, source credits, CLI grouping, website installation links and workflow documentation for the new package layout.

## 1.3.0

- Add requested visual HTML and interactive explanation guidance directly to Atlas Explain, usable alone or with its methods. Adapt Big Pics Little Words with source attribution and the Effective HTML MIT license link in the README, without registering another watched source.

- Rename bundled `SKILL.md` references to ordinary Markdown filenames so hosts expose only public Atlas entrypoints. Update local links and source receipts, preserve original upstream snapshots, and reject nested skill entry filenames during package validation.

- Adopt ten reviewed upstream updates: fresh-context reviewers and research agents, cross-family Arena judging, version-aware Motion 14.2 acceleration guidance, the States switcher styling fix and a corrected Source-Driven citation. Retain the current Adversarial method after reviewing Interrogate’s incompatible executable-only rewrite; record declined revisions so the watcher reports the decision without reopening the same update.

- Consolidate ISO-GLOW and Colorfigures under their existing pristine source snapshots and Atlas Figures methods; remove duplicate standalone packages and install listings while preserving author credits and licenses.

- Let Atlas Explain select and combine methods from the conversation. Teach guides learning using How and Why; show options when requested and clarify only when ambiguity materially changes the work.

- Let Atlas Figures proceed directly with an explicitly chosen treatment; show the menu and recommendation only while the choice is open.

- Add April Zhu’s Playable as an optional, manually invoked standalone creative skill from her download with complete assets, MIT license, source fingerprints and prominent author credits. Keep the workflow and assets verbatim, record the manual-invocation metadata patch, and leave it outside the shared stack and Figures chooser.

- Sharpen automatic skill descriptions around concrete task and decision triggers.
- Make cross-family review and subject preferences the default in Team Up and its shared selection policy. Add Council as shorthand for three independent model families when available.
- Rename Atlas Verify’s Run method to Behavior so “run QA” reads as a general verification request.
- Rename Atlas Review’s Code mode to Standards & Spec, preserving its two independent axes and open-ended selection of other review methods.
- Add Catch Up to Atlas Explain using Pstack Ketchup and bundled Bro voice guidance. Replace standalone Recap in the shared stack.
- Add the manually invoked Atlas Verifiers chooser with Create, Maintain, Formal Create and Formal Maintain. Move reusable-verifier authoring out of Atlas Verify, which offers Behavior, UI Stress and Performance.
- Add Atlas Debug with Matt Pocock’s diagnosis workflow and requested expected-versus-actual explanations rendered with Pele. Recommend Statechart independently from Pstack in the shared stack, including as Formal Create’s conditional TLA+ dependency.
- Refresh Atlas Mode, Setup, the shared stack and website documentation for the current skill and method selection.

## 1.2.0

- Add an interactive Anatomy workflow figure with five selectable stations, stage inputs and outputs, copyable requests, and a review feedback route. Preserve the upstream renderer and MIT license.

- Keep grouped skill navigation available across the website, with a mobile directory toggle. Add a Workflow walkthrough with copyable prompts, expected outputs, optional stack companions and browser/review setup links.

- Adopt the 18 open upstream updates: Jakub’s interface methods at `592aedc` and Pstack’s selected methods at `f51fdeb`. Refresh accessibility, root-cause, idempotency and test-quality guidance; preserve Atlas routing, motion ownership, scoped repairs and host/model selection. Retire the superseded lead-judgment count-cap patch.

- Add the optional, manually invoked Atlas Figures chooser with six treatments, complete supporting assets, original licenses and source receipts. Keep creative packages outside the shared stack.

- Add Jakub Krehel’s Explain Interface to Atlas Explain and an explicitly requested States workbench to Atlas Craft, with pinned support files, source credits and replayable adaptations.

- Add a Skills CLI marketplace catalog grouping Atlas workflows, optional creative skills and standalone utilities.

- Add the optional, manually invoked Skill Source Composition utility for applying Atlas’s source-maintenance methodology in other projects.

- Refresh optional Colorfigures from April Zhu’s download with full rotation, see-through mechanisms, zoom, mobile controls and new examples.

- Add Animation Performance to Atlas Motion and UI Stress to Atlas Verify, preserving their distinct diagnosis and verification scopes.
- Add a conditional Mobile Web reference to Atlas Craft without adding a mode; correct shared Layout guidance about software-keyboard clearance.
- Update method discovery, Atlas Mode guidance, source credits and website examples for the new references.

## 1.1.0

- Add Atlas Implement, Verify, Grill, Wayfinder, Explain, Retro and the manually invoked Atlas Mode entry point.
- Expand Review with adversarial, impact and static methods; Team Up with Arena, Swarm and optional model-family preferences.
- Add technical writing and Unslop guidance to Writing for Humans.
- Make Tracking local by default, add optional Audit Trail and specialist review selection, and restore interactive Plannotator handoff with parent ownership for delegated work.
- Bundle shared upstream methods and required supporting files with source receipts and replayable adaptations; keep unchanged complementary skills independently available.
- Refresh the website with method examples, source credits, and the public stack manifest with terminal and interface installation guidance.

Collection versions identify the Atlas repository as a whole. Source receipts identify the upstream revisions carried by individual packages.

## Earlier unversioned history

The original AFK collection baseline recorded an independently testable copy of the opinionated collection and validation for manifests and referenced assets. Atlas collection releases start at v1.1.0 in this changelog.
