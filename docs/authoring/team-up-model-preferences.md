# Team Up model preferences

Maintain the runtime policy in `skills/team-up/references/selection.md` and the preference table in `skills/team-up/references/model-preferences.md`. Build packages after editing: the same authored inputs are bundled into Team Up, Engineering Principles and Snap Out of It. Keep dataset provenance and refresh methodology here rather than in runtime instructions.

## Coding cost/intelligence baseline, 2026-11-30

Use the [user-selected Slopalytics view](https://slopalytics.com/?frontier=true&hide-reasoning=none,max,xhigh&models=gpt-6-astra,gpt-6-1-sol,gpt-6-1-terra,gpt-6-luna,claude-opus-5-5,claude-fable-5-1,gemini-4-argon,muse-wonder-full,claude-sonnet-5-5,claude-haiku-5-5,gemini-4-hydrogen&code=true): cost versus intelligence with `code=true`, `frontier=true`, and `hide-reasoning=none,max,xhigh`. The selected model families are GPT-6 Astra, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Luna, Claude Opus 5.5, Claude Fable 5.1, Gemini 4 Argon, Muse Wonder Full, Claude Sonnet 5.5, Claude Haiku 5.5 and Gemini 4 Hydrogen. The retained measured variants have low, medium or high effort. Sonnet is included; do not use the site's different default model selection.

The source was the dataset embedded in Slopalytics’ deployed [index-Cc7QKlW_.js](https://slopalytics.com/assets/index-Cc7QKlW_.js), read on 2026-11-30. The dataset reports `fetchedAt: 2026-11-18T23:50:20.540Z`, contains 763 total variants and identifies Artificial Analysis as its source. This is the served snapshot, not a claim that measurements are current to the review date.

## Projection

Use each selected variant's `code` metrics, not its top-level general Intelligence Index metrics. The deployed view describes Code only as Terminal-Bench 4.0 and FrontierCode 2.0, equally weighted. Exclude the user's named effort levels and rows without measured coding cost or intelligence. Sort by ascending cost, breaking cost ties by descending intelligence; retain each strict new intelligence maximum. This matches the deployed site's Pareto selector. Use exact values for dominance; round only for presentation.

- GPT column: recompute within the selected OpenAI models.
- Claude column: recompute within the selected Anthropic models, including Sonnet.
- Mixed column: compute across all the user's selected families. Gemini 4 Hydrogen high is the only non-GPT, non-Claude survivor; Fable, Argon and Muse contribute none in this served filtered snapshot. One surviving point does not warrant a separate Gemini column.

Family columns are conditional frontiers, not the same as the global frontier. Preserve the user's subject and review-independence preferences separately. Cost means benchmark USD per task, not subscription charges or observed repository-task cost. Runtime guidance reads row order as capability, since frontier order by cost is also order by intelligence; the user works on subscriptions and handles usage limits by failing over. Sonnet and Opus variants are labelled “with fallback” in the benchmark; a host's same-named effort setting is not proof of the same configuration. Skip unsupported settings rather than inventing aliases or effort mappings.

## Resulting changes

Terra low, medium and high enter all relevant ladders. Luna high remains on the coding frontier, even though the broader general-index frontier would drop it. Sol low is dominated by Terra medium; Sol medium is dominated by Terra high. The latter score difference is tiny (39.2424 versus 39.2230), without uncertainty estimates in this dataset; the exact selector excludes Sol medium, but this is not proof of a meaningful capability difference on real tasks. Both remain eligible as supported alternatives when a frontier choice is unavailable or task evidence favors them.

Within Claude, Haiku high dominates Sonnet medium and Opus low; Sonnet high and Opus medium/high survive. In Mixed, Haiku medium is dominated by Terra low, and Sonnet high and Opus medium are dominated by GPT choices. Their family-column inclusion preserves the user's Claude preference for appropriate assignments. Astra high extends the measured coding frontier beyond Sol high. Opus 5.6 has no entry in this served dataset, so it is removed from the benchmark-based table without implying anything about availability elsewhere.

The 2026-11-30 refresh added Gemini 4 Hydrogen (released 2026-11-12). Its high setting (43.41 at $2.67) enters Mixed between Sol high (42.65 at $0.71) and Opus high (44.18 at $3.54); its low and medium settings are dominated. It also clears the behavior-tracing review floor, so it is named there. The GPT and Claude columns are unchanged. Gemini 4 Neon medium (43.97 at $2.62) would dominate Hydrogen high but sits outside the selection: the user reaches it only through a work-only provider.

## Review floors, 2026-12-08

Leonardo asked that the lowest tiers not hold review seats, after a Luna Standards pass in Stark 17. The earlier floor covered only behavior-tracing review, and Atlas Review's description of Standards as a rule-and-smell pass, together with the lowest-suitable-row rule and the added-independence-seat allowance, left room for Haiku and Luna. Every review seat now starts at row 4 of its family column (Sonnet 5.5 high, GPT-6.1 Terra low) or Gemini 4 Hydrogen high; the behavior-tracing floor is unchanged. Haiku and Luna keep legwork and narrow checks that report to a capable reviewer.

The evidence is directional: vendor and practitioner reports rather than a controlled benchmark. They showed small models missing most seeded bugs in a full-review role ([Quickchat](https://quickchat.ai/post/same-model-six-code-reviewers-38-to-81-percent-of-the-bugs)), Haiku 5.5 accepting 51–78% of wrong patches depending on effort ([i10x](https://i10x.ai/news/ai-code-reviewer-effort-claude-wrong-patches-study)), and lower precision than Opus from nitpicks and intent misreads ([dev.to](https://dev.to/ces107/i-benchmarked-ai-code-review-skills-on-18-seeded-bug-prs-detection-was-a-tie-trust-wasnt-f7b)). A counterexample found Haiku 4.5 ahead of Sonnet 4.6 on review F1, but with sharp degradation on large and real diffs ([arXiv 2606.15689](https://arxiv.org/pdf/2606.15689)). Revisit the floor when a controlled review benchmark covers the current small models.

## Refresh

Inspect the deployed dataset, URL selections and frontier selector together. Preserve Code only, the selected families and effort exclusions. Keep the served dataset date distinct from the review date. Cross-check newly added model identity against the benchmark's primary source when needed. Rebuild and validate all consumers after editing the authored inputs. The frontier is a cost/coding-performance heuristic, not a universal capability ranking or an instruction to traverse every row. For other domains, preserve family fit and task-specific judgment.
