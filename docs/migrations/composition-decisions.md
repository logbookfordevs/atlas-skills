# Composition decision history

Historical rationale for the current stack. For maintenance procedures, use [Skill maintenance](../authoring/source-composition.md).

## Current packages

The active stack preserves atomic operations. HTML UI composes HTML Wireframe and HTML Prototype as Wireframe and Model; Matt’s Prototype stays independent upstream. Atlas To Spec and Atlas To Tickets are separate patched packages, preserving the prior adaptations and ticket templates. Review carries patched Code Review, verbatim Review Animations, Interface Audit/Changes and Motion Audit. Static Review is retired from the active package; project validation owns lint and typecheck execution. Craft provides Color, Type, Layout, Accessibility, UI Polish and Copy. Its six domain methods are shared with Review through one maintained source record per method; each package carries a complete portable copy. Motion provides Animate, Fluid and read-only Opportunities. React Native/Expo motion remains outside the composition. Entry and supporting-file patches replace sibling calls with direct links to bundled methods. Unadapted supporting files and pristine upstream snapshots remain verbatim.

Craft and Review also carry Animate and Apple Design as conditionally loaded rule references. The shared Motion ownership ruling gives UI Polish surfaces and icons, Animate transition decisions, and Fluid gesture physics. UI presets yield to the owner, including conflicts in preserved supporting examples. Review's copies supply criteria and do not authorize implementation; Motion Audit writes plans and hands execution off. PE Verify remains independent for behavioral QA evidence.

Writing for Humans originally carried the complete verbatim Stop Slop tree. The later editorial-catalog replacement below records its retirement.

Decide, Design and Specify are retired as active umbrella entries. Their prior files are recoverable from Git history. Their former unchanged independent methods remain recommended upstream; source receipts are retained only for active consumers.

Tracking Implementation stays automatic alongside any executor, with its checkpoint policy preserved. Its obsolete Code Review dependency name now resolves to Atlas Review. Team Up, the manual ZERO-based Animated-Driven Frontend and manual Atlas Setup remain independent. The explicitly retired Ask, Code Grill, Design Grill, Create Agent and Code Review Verdicts remain absent; prior cleanup retirements remain in the archive receipt.

## Independent authored utilities

`animated-driven-frontend` replaces AFK Animated-Driven Frontend as a manually invoked engineering utility. Its three authored references preserve knowledge from the prior Narrative Systems and Immersive Pipeline material: progress synchronization, segment lifecycle, hold gates, gestures, render-anchored feedback, asset conversion/loading, upload queues, adaptive quality, shaders and real-device performance. Cinematic direction, production binders, creative greenlights and Workprint are excluded from the active package.

The engineering source is Sindhur Dutta’s [ZERO: The Engineering Behind a Defiant Interactive Narrative](https://tympanus.net/codrops/2026/07/17/zero-the-engineering-behind-a-defiant-interactive-narrative/) (Codrops, July 17, 2026). References are Atlas-authored generalizations; no article text, code or assets are bundled, and no upstream license or immutable repository pin is invented. Future specialized knowledge should earn a conditionally loaded reference rather than broaden the current package speculatively. The previous cinematic skill remains historical content under legacy, not an active catalog entry.

`team-up` replaces AFK Architect. It is model-invoked and focuses on delegation value and deliberate custom-role/model/effort selection. Configurable assignments use explicit supported controls; fixed custom-agent configurations remain authoritative. General assignment and integration checklists, fresh-context mandates, recursive-delegation restrictions, and mandatory spoken selection rationales were removed: those were not the observed failure this utility addresses. This pruning follows Writing for Agents and the supplied Claude anti-patterns, alongside the [Astra prompting guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra). The old archive is historical, not a live distribution. Model behavior still needs evaluation; passing package checks does not establish prompting efficacy.

## Cleanup checkpoint

The 17 inactive source records and 62 exclusively referenced files were removed. Active sources, methods, patches, supporting trees and required licenses remain. Tests use independent fixtures for source and notice integrity rather than requiring abandoned production sources. Brainstorming Facilitator, PR Story Flow Mermaid and Structured Debugging are explicitly retired, including their legacy directories. Tracking Implementation was excluded from this work.

## Tracking artifact presentation

Tracking bundles the complete [Show Me source by Dex Horthy / HumanLayer](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md) verbatim, with its frontmatter, examples and MIT notice. The pin and active consumer are registered for upstream review. Independent Show Me remains manual and independently installable.

Tracking loads Show Me when creating or updating the Implementation Record. Show Me governs artifact presentation throughout the work; Tracking defines the required information, structured state, evidence, commit policy and acceptance gate. Each relevant part can use a presentation suited to its content, without a fixed body layout. Complete findings, judgments, resolutions and evidence remain inspectable. Markdown stays the local record format; focused HTML views follow the existing secondary-representation agreement. The authored integration uses the host’s file-opening mechanism.

The original Review Guides reference retains the product and design acceptance journeys, separately from Show Me’s artifact presentation. Resume consolidates repeated policies, and the notes/ADR examples are removed while the main boundary remains. The legacy core remains the baseline; this integration changes presentation rather than its evidence or acceptance contracts.

## Verification and downstream review methods

Atlas Verify now selects Run, Create, Maintain and Performance. PE Verify remains the complete Run method and report engine, loaded through a reference while its scripts, schema, fixtures and evidence assets retain their package-root paths. Create and Maintain carry Pstack's reusable project-verifier lifecycle and full feature-map examples. Performance carries its benchmark checklist. The composition resolves different write authority and output contracts rather than requiring every method for every request. Project-verifier maps feed selected behavior and entrypoint evidence into the existing feature/list schema; lifecycle outcomes stay separate. No report schema or renderer behavior changes.

Atlas Review adds Interrogate as Adversarial and Blast Radius as Impact. Independent same-intent synthesis stays separate from Code's Standards and Spec axes. Impact uses source/history tracing and existing checks or owned isolated scratch proofs. Patches remove fixed provider slugs, automatic model-table PRs, count-based blockers and external skill calls that would leave these packages incomplete. Concrete risks and evidence govern findings; review does not authorize product fixes.

The five Pstack sources come from the declared modified standalone mirror `backnotprop/pstack@1f0f9c3bac03c4297f6fc8f7644fa412eda57085`, under its MIT notice. They are not claimed byte-equivalent to Cursor's distribution. Each retains pristine entry/support snapshots, independent hashes, replayable adaptations and watcher registration. Interrogate's reviewer template remains verbatim; its quality lens, rubric and lead judgment have explicit evidence/authority patches. No global Pstack rules or principle library is injected. TDD and the remaining adoption candidates are outside this implementation.

## Explain modes and independent Teach

Atlas Explain composes Pstack How, Why and conversational Teach with Interface. Catch Up, originally composed here, moved to the optional `catch-up` utility. The agent selects and combines methods from the conversation, offering options when asked and clarifying only when ambiguity materially changes the work. Teach supplies conversational pacing and loads How and Why directly. The consequential scope ruling permits Teach's bounded rationale investigation while preserving Why's full-sweep default for standalone requests; excluded sources remain visible as exclusions rather than false unavailability or empty searches.

The How and Why adaptations replace fixed host/provider settings with available read capabilities and bounded or sequential role execution. Why keeps its confidence framework and complete source playbooks. Teach's explanation editing preserves rationale confidence, citations, uncertainty and coverage gaps above Unslop's style rules, and visual teaching has an honest fallback when image generation is unavailable. Unslop is carried verbatim only as Teach's private dependency; the broader writing-catalog decision remains open. All four sources retain the same modified Pstack mirror pin, individual MIT notices, pristine support trees and watcher records.

Matt Pocock's Teach is independently installable as `teach`, with its complete entry, four format references and original manual invocation metadata unchanged at `mattpocock/skills@49dd158d1076134a641b33efb035946536778336`. Atlas distributes this original-name package without rebranding it or folding its durable lessons and exercises into Explain. The shared stack selects that package once from Atlas instead of separately installing it from Matt's repository. Its source receipt remains verbatim; no upstream agent metadata is nested inside Explain.

## Architect as an implementation method

Atlas Implement adds Architect as a selective design-first method. The complete Pstack workflow and three support references preserve grounding, caller-first usage/types, competing designs, synthesis, opt-in checkpoints, implementation and evidence-triggered redesign. Arena is a private required comparison method; its public placement remains undecided. Candidate runners produce isolated sketch artifacts and do not recursively orchestrate Architect. Two structurally distinct candidates are required even when generic Arena's dropout/convergence paths would otherwise permit one shape.

When TDD is also selected, design stubs stay outside the executable product, and sketch validation is not red/green behavior evidence. The chosen public interface feeds the existing seam agreement and vertical implementation loop. Source-Driven establishes version-sensitive constraints. User design-only scope, requested checkpoints, project verification boundaries and commit policy take precedence over default implementation or temporary scaffold breakage. No tracking-specific runtime contract is added.

How, Why and Interrogate are shared from their existing source records and fully bundled in Implement. Fourteen principle entries supply Architect/Arena's contextual dependency closure. Boundary Discipline qualifies internal trust; Fix Root Causes retains justified guards/comments and authorized scope; Prove It Works uses the agreed evidence convention instead of invoking the still-undecided external audit workflow. The remaining eleven principle entries are verbatim, including their existing relative context-window link. All new sources use the same modified Pstack mirror pin and separate MIT notices, snapshots, patches and watcher registration. This packaging does not adopt the principles globally, and Matt TDD's method remains unchanged.

## Team Up comparison and coverage methods

Team Up adds Arena and Swarm as selectable methods while ordinary delegation remains the default. Its original role/model/effort policy is disclosed into one authored selection reference, with the existing model ladder unchanged. Every method uses that policy; selection-only calls return to their caller instead of recursively starting Arena or Swarm.

Arena shares its maintained source with Architect and carries the complete four-principle closure in Team Up. The shared selection policy and ladder are also bundled in Implement, so Architect remains independently usable. Caller-specific candidate minimums and validation criteria stay with the caller; generic Arena reports its actual runner/judge roster and gaps.

Swarm preserves partition, race and hybrid shapes, declared winner policy, revision/measurement evidence, one retry for missing evidence, and explicit coverage gaps. Patches replace fixed cloud/Cursor/provider defaults with bounded host execution, current-environment scope and sequential fallback. Worker writes inherit task authority; selected winners require actual artifact/evidence checks, and remaining workers and cleanup are accounted for. Swarm's source and MIT notice use the same immutable modified Pstack mirror baseline. No automatic external publication or audit workflow is added.

## Technical documentation within Writing for Humans

Writing for Humans adds the complete Pstack Technical Writing method behind a technical-documentation loading condition. Its Diátaxis, Google developer style, STE and Global English layers remain available, along with the worked example. Adaptations resolve strict document separation, certainty, sentence length and code formatting against the existing author/reader contract, evidence and repository conventions. Mixed READMEs and RFCs may use sections with distinct purposes; uncertainty and exact technical strings survive editorial rules.

The method reuses the existing verbatim Stop Slop tree instead of importing a second editorial pass or requiring Unslop catalog-maintenance output. The broader Unslop choice stays open. The authored PR-description reference and its routing are removed; Matt's independently selected `pr` skill owns PR writing. Retained legacy files are unchanged.

Technical Writing uses the same pinned modified Pstack mirror and MIT notice as the other adopted methods, with pristine source bytes, an independent source record, a replayable patch and watcher registration. Package checks validate distribution integrity; no comparative writing-quality trial is claimed.

## One shared editorial catalog

Unslop replaces Stop Slop in Writing for Humans and remains bundled in Explain for Teach. Both consumers carry identical bytes from one maintained source record, now classified as patched. Technical Writing points directly to this catalog without adding a second pass. Stop Slop's active source registration, bundled tree and license are retired; retained legacy baselines remain unchanged.

The patch preserves meaning, author voice, factual qualifications, uncertainty, citations and exact technical strings above style patterns. Punctuation and domain terminology become contextual guidance, and useful general guidance or requested narrative purposes survive the specificity rule. Stable upstream rule IDs remain intact. The original Unslop snapshot, immutable mirror pin, MIT notice and watcher contract are preserved, with one replayable patch shared by both packages. Distribution checks do not establish comparative writing quality.

## Optional decision audit in Tracking

Tracking adds Audit Trail on explicit request, or when resuming a record that already selected it. The complete Pstack Show Me Your Work source is carried with its unchanged TSV header and logging helper. The mode logs decision points, pivots, results and blockers, preserves append-only corrections and interleaved-run ownership, and links its canonical TSV from Execution Evidence. Only this opt-in adds another required artifact; the Tracking Home remains the owner of mutable implementation state. HumanLayer Show Me remains the presentation method.

The adaptation uses host-supported, run-identified transcript access instead of hardcoded session paths. Audit coverage remains bounded to the run's row stretches. A different-model-family read-only review is requested when available; missing transcripts, delegation or family diversity are explicit gaps, and neither self-review nor an unperformed "No flags" substitutes for the missing evidence. Attention is delivered at checkpoint handoffs rather than every progress reply. Findings feed the existing record and do not create a second code-review or acceptance gate.

The log follows Tracking's artifact, delivery and commit conventions, including accessible attachments for remote homes. Shared Unslop and the complete Encode Lessons in Structure principle are bundled as conditional dependencies; the principle does not authorize unrelated tooling changes. The new source uses the same modified Pstack mirror pin and MIT notice, with pristine support snapshots, hashes and a replayable entry patch. The helper and header remain verbatim; no independent Show Me Your Work installation is needed.

## Retro diagnosis and enforcement

Retro now composes Matt's retrospective as Diagnose and Pstack Correct as Enforce under the original `retro` invocation. Plain Retro remains advisory. An explicit prevention request authorizes Enforce for its identified scope; an ordinary correction never triggers repairs. Combined requests reuse adequate diagnosis and do not ask for approval already supplied.

Matt's complete categories and severity-ordered recommendations remain, with available skill/transcript loading and an explicit advisory boundary around recommendations to build checks. Correct retains distinct recurrence evidence, architecture/types/checks-first prevention and proof against a real past mistake. Its automatic correction trigger, unconditional per-class commits and mandatory agent-rule table are replaced by bounded authority, repository delivery policy and existing enforcement/evidence conventions. Local proof, CI configuration and observed CI execution remain separate claims. No automatic remote publication or unrelated architectural cleanup is added.

The Matt source uses `49dd158d1076134a641b33efb035946536778336`; its original agent metadata is preserved only in snapshots. Correct uses the existing modified Pstack mirror pin. Both carry their MIT notices, pristine entries and replayable patches. The package owns its manual invocation metadata. The stack moves `retro` from Matt to Atlas, selecting one installation. Writing for Agents remains a declared conditional external companion for instruction assessment/authoring; absence is disclosed while independent work continues. No legacy baseline is changed.

## Retro package prefix

The composed Retro package is renamed to `atlas-retro`, with stack selection, invocation metadata and source ownership updated together. Diagnose remains the advisory default and Enforce remains explicit. Upstream source identities and behavior patches stay unchanged. The general prefix policy remains undecided.

## Independent Teach, diagnosis and simplification

The unchanged Matt Teach, Diagnosing Bugs and Addy Osmani Code Simplification methods return to direct upstream stack selections as `teach`, `diagnosing-bugs` and `code-simplification`. Their Atlas package wrappers, carried source registrations and unused source snapshots are removed. Tracking's optional simplification dependency and workflow references now resolve to the original skill name. No composed method depends on the removed carried trees; Atlas Explain retains its separate Pstack Teach method. Retained legacy baselines remain intact. Existing personal installations are not modified by this repository change.

## Interrogate retirement

Interrogate/Adversarial is retired from Atlas Review and Implement’s Architect workflow. Its active handoffs, bundled references, source registration and exclusive source inputs are removed. Existing Standards & Spec, Impact and Arena workflows retain their scopes. No replacement dialogue protocol is introduced; that decision remains open.

## Implementation methods and delivery

`atlas-implement` is renamed to `engineering-principles`; Architect, TDD and Source-Driven remain its implementation methods with their source records intact. The Core adds the manually invoked `implement`, imported from Leonardo’s supplied authored workflow, for review/PR/CI delivery. Matt Pocock’s Implement Spec is pinned and patched into its All Tickets mode rather than selected as a separate external skill. Ticket-graph coordination retains fresh workers, isolated worktrees, dependency-frontier scheduling and one integration branch; the coordinator runs delivery once for the complete result. Local tickets need no tracker bootstrap, worktree reconciliation preserves existing work, and closure follows the actual tracker mechanism. Existing personal installations are not changed by this repository migration. The old website reference URL redirects to Engineering Principles.

## Challenge and optional utilities

Challenge composes pinned, patched Pstack Interrogate, tstack Council and Addy Osmani Doubt-Driven Development. Interrogate owns independent attempts to disprove the assessment and lead verification; Council extends the subjects and preserves evidence-backed objections and unknowns; Doubt supplies context extraction, reconciliation and bounded review. Team Up’s existing adapted Arena supplies Phase A steps 3–4, Phase B and Phase F, under Challenge’s brief and evidence contract. Reviewer count follows scope rather than a fixed three-provider council. Product changes and publication remain outside review authority.

Reality Check becomes Snap Out of It with its advisory reviewer brief preserved. Snap Out of It and Writing for Humans move into `utility-skills/` with Challenge, outside the shared Core selection. The package builder and reviewed adoption now support registered utility directories, preserving receipts and update coverage rather than treating directory grouping as source retirement. Existing personal installations and retained legacy baselines are unchanged.

## Minicharts in Atlas Figures

Minicharts becomes the seventh Figures treatment rather than a separate Atlas Charts package. Figures remains a user-selected catalog: Minicharts owns chart type selection, data handling, scale, drawing, touch interactions and validation. Its method, engine, examples and build/check scripts are verbatim. Only the bundled README entry-filename pointer is patched. The supplied author ZIP and extracted files have matching bytes; the archive and each selected file are fingerprinted. April Zhu’s MIT license, Cathryn Lavery adaptation notice and generated-page credit remain intact. Updates are manual-download reviews, like ISO-GLOW and Colorfigures. A separate chart catalog can be evaluated when more distinct chart methods warrant one.
