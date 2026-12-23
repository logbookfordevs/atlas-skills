# Team Up model preferences

Maintain the runtime policy in `skills/team-up/references/selection.md` and the preference table in `skills/team-up/references/model-preferences.md`. Build packages after editing. Team Up owns both files; other packages reach them through a declared dependency on Team Up instead of carrying copies. Keep dataset provenance and refresh methodology here rather than in runtime instructions.

## Coding cost/intelligence baseline, 2026-12-22

Use the [selected Slopalytics view](https://slopalytics.com/?frontier=true&hide-reasoning=none,max,xhigh&models=gpt-6-3-astra,gpt-6-2-sol,gpt-6-1-terra,gpt-6-luna,claude-opus-5-6,claude-sonnet-5-6,claude-haiku-5-5,claude-fable-5-2,gemini-4-argon,gemini-4-hydrogen,muse-wonder-full&code=true): cost versus intelligence with `code=true`, `frontier=true`, and `hide-reasoning=none,max,xhigh`. It keeps the user's original families at their current versions: GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna, Claude Opus 5.6, Claude Sonnet 5.6, Claude Haiku 5.5, Claude Fable 5.2, Gemini 4 Argon, Gemini 4 Hydrogen and Muse Wonder Full. The retained measured variants have low, medium or high effort. Do not use the site's different default model selection.

The source was the dataset embedded in Slopalytics’ deployed [index-BmKiH7wB.js](https://slopalytics.com/assets/index-BmKiH7wB.js), read on 2026-12-22. The dataset reports `fetchedAt: 2026-12-22T08:44:24.125Z`. This is the served snapshot, not a claim that measurements are current to the review date.

## Projection

Use each selected variant's `code` metrics, not its top-level general Intelligence Index metrics. The deployed view describes Code only as Terminal-Bench 4.1 (40%) and FrontierCode 2.0 (60%). Scores from snapshots with other weights or benchmark versions are not comparable. Exclude the user's named effort levels and rows without measured coding cost or intelligence. Sort by ascending cost, breaking cost ties by descending intelligence; retain each strict new intelligence maximum. This matches the deployed site's Pareto selector. Use exact values for dominance; round only for presentation.

- GPT column: recompute within the selected OpenAI models.
- Claude column: recompute within the selected Anthropic models, including Sonnet.
- Mixed order: compute across all the user's selected families. No Gemini, Fable or Muse variant survives in this snapshot.

Family columns are conditional frontiers, not the same as the global frontier. Preserve the user's subject and review-independence preferences separately. Cost means benchmark USD per task, not subscription charges or observed repository-task cost. Runtime guidance reads row order as capability, since frontier order by cost is also order by intelligence; the user works on subscriptions and handles usage limits by failing over. A host's same-named effort setting is not proof of the benchmarked configuration. Skip unsupported settings rather than inventing aliases or effort mappings.

## Resulting changes

Code scores and USD per task in this snapshot:

| Model | Low | Medium | High |
| --- | --- | --- | --- |
| Claude Opus 5.6 | 58.47 at $1.35 | 58.22 at $1.45 | 59.00 at $1.93 |
| Claude Sonnet 5.6 | 45.14 at $0.57 | 49.76 at $0.77 | 54.26 at $1.39 |
| Claude Opus 5.5 (replaced) | 22.03 at $1.37 | 41.06 at $2.83 | 43.98 at $3.83 |
| Claude Sonnet 5.5 (replaced) | 12.36 at $0.66 | 18.70 at $0.82 | 32.89 at $1.33 |
| GPT-6.3 Astra | 33.34 at $0.47 | 51.11 at $1.21 | 52.63 at $2.49 |
| GPT-6.2 Sol | 33.97 at $0.27 | 46.25 at $0.55 | 47.37 at $0.70 |

Opus 5.6 tops the ladders and Opus low displaces Astra high from Mixed. Sonnet 5.6 low scores above Opus 5.5 high, so Sonnet moves from one marginal Claude row to two, and Sonnet medium enters Mixed. Its low setting dominates Haiku high, which leaves the table; Terra low dominates Luna high.

Several exclusions are near-ties without uncertainty estimates, not proof of a meaningful capability difference: Opus 5.6 medium scores 0.25 below low, and Sonnet 5.6 high costs $0.04 more than Opus low. Both remain eligible alternatives. Gemini 4 Hydrogen high (44.22 at $2.67) is now dominated and leaves Mixed, but stays named in the review floors as a cross-family option. The 5.6 models were released on 2026-12-21, so recheck these figures at the next refresh.

## Review floors

On 2026-12-23 Leonardo set the Terra floor for behavior-tracing review to high; the runtime text had named Terra without an unambiguous effort.

On 2026-12-22 the Claude floors moved to the current models. Every review seat starts at Sonnet 5.6 low, the lowest Claude row above Haiku. Behavior-tracing review starts at Sonnet 5.6 medium instead of Opus 5.5: it scores 49.76 against 43.98 for Opus 5.5 high. This is inferred from coding scores, not a review benchmark. The rationale below dates from 2026-12-08.

Leonardo asked that the lowest tiers not hold review seats, after a Luna Standards pass in Stark 17. The earlier floor covered only behavior-tracing review, and Atlas Review's description of Standards as a rule-and-smell pass, together with the lowest-suitable-row rule and the added-independence-seat allowance, left room for Haiku and Luna. Every review seat then started at Sonnet 5.5 high, GPT-6.1 Terra low or Gemini 4 Hydrogen high; the behavior-tracing floor was unchanged. Haiku and Luna keep legwork and narrow checks that report to a capable reviewer.

The evidence is directional: vendor and practitioner reports rather than a controlled benchmark. They showed small models missing most seeded bugs in a full-review role ([Quickchat](https://quickchat.ai/post/same-model-six-code-reviewers-38-to-81-percent-of-the-bugs)), Haiku 5.5 accepting 51–78% of wrong patches depending on effort ([i10x](https://i10x.ai/news/ai-code-reviewer-effort-claude-wrong-patches-study)), and lower precision than Opus from nitpicks and intent misreads ([dev.to](https://dev.to/ces107/i-benchmarked-ai-code-review-skills-on-18-seeded-bug-prs-detection-was-a-tie-trust-wasnt-f7b)). A counterexample found Haiku 4.5 ahead of Sonnet 4.6 on review F1, but with sharp degradation on large and real diffs ([arXiv 2606.15689](https://arxiv.org/pdf/2606.15689)). Revisit the floor when a controlled review benchmark covers the current small models.

## Image generation

On 2026-12-23 Leonardo questioned an Opus lead that chose GPT-6.3 Astra medium for a Codex image task. The ladders rank coding ability and say nothing about images. In OpenAI's [image generation guide](https://developers.openai.com/api/docs/guides/image-generation), the mainline model rewrites the prompt and calls the tool, while a separate GPT Image model renders. The mainline model therefore matters for interpreting the brief and checking the result, not for rendering. The Terra, Sol and Astra starting points are judgment from that split, not a measured comparison; revisit them if a same-brief trial shows a visible difference.

## Refresh

Inspect the deployed dataset, URL selections and frontier selector together. Preserve Code only, the selected families and effort exclusions. Keep the served dataset date distinct from the review date. Cross-check newly added model identity against the benchmark's primary source when needed. The runtime states Mixed as a line relative to the GPT rows; replace it with a full list if the two orders stop sharing a prefix. Rebuild and validate after editing the authored inputs. The frontier is a cost/coding-performance heuristic, not a universal capability ranking or an instruction to traverse every row. For other domains, preserve family fit and task-specific judgment.
