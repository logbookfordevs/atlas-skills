# Model preferences

- **Role fit:** prefer Haiku and Luna for legwork: discovery, exploration, broad scanning, extraction, summarization and surfacing patterns with concrete evidence. They may run a narrow, bounded check that reports to a reviewer, but never hold a review seat. Prefer stronger models for implementation, interpretation and consequential decisions.
- **Review floors:** start every review seat (Standards or other rule-and-smell passes, audits, second opinions and council judges) no lower than Sonnet 5.5 / high, GPT-6.1 Terra / low or Gemini 4 Hydrogen / high. Start behavior-tracing review, such as a Spec review, no lower than Opus 5.5, GPT-6.1 Terra or Gemini 4 Hydrogen / high. Use a comparable model from another family when none of these is available. Only an explicit user choice lowers a floor; the other preferences here are defaults, so judge the actual assignment and depart when warranted, including when identifying patterns itself requires substantial judgment.
- **Family fit:** GPT for correctness and robustness; Claude for experience design and architecture. Apply subject preferences to specialist evaluation and design/planning; ordinary execution uses task fit.
- **Independence:** for reviews, audits and second opinions, prefer a suitable reviewer from another family than the lead. When the preferred other family isn't available, take the cross-family seat from any provider your instructions list that offers another family before falling back to the lead's family. This does not add a seat by itself. An added independence seat, such as a second judge or council member, meets the same review floor.
- **Capacity:** within the chosen family, pick the lowest row that fits the task's risk; use Mixed when no family is favored. When a seat hits a usage or rate limit, reassign it to the next suitable option: another family, or the nearest row that still meets any floor. These are model families, independent of harness.
- **Other options:** for an unlisted family or an empty supported ladder, assess the reliable available alternative that best fits the task.

## Model and effort ladders

Rows run from least to most capable along the coding-benchmark cost/intelligence Pareto frontier, limited to low, medium and high effort. Pick a suitable starting point; the rows are choices, not mandatory review rounds.

| Order | GPT family | Claude family | Mixed |
| --- | --- | --- | --- |
| 1 | GPT-6 Luna / low | Haiku 5.5 / low | GPT-6 Luna / low |
| 2 | GPT-6 Luna / medium | Haiku 5.5 / medium | GPT-6 Luna / medium |
| 3 | GPT-6 Luna / high | Haiku 5.5 / high | Haiku 5.5 / low |
| 4 | GPT-6.1 Terra / low | Sonnet 5.5 / high | GPT-6 Luna / high |
| 5 | GPT-6.1 Terra / medium | Opus 5.5 / medium | GPT-6.1 Terra / low |
| 6 | GPT-6.1 Terra / high | Opus 5.5 / high | Haiku 5.5 / high |
| 7 | GPT-6.1 Sol / high |  | GPT-6.1 Terra / medium |
| 8 | GPT-6.3 Astra / high |  | GPT-6.1 Terra / high |
| 9 |  |  | GPT-6.1 Sol / high |
| 10 |  |  | Gemini 4 Hydrogen / high |
| 11 |  |  | Opus 5.5 / high |
| 12 |  |  | GPT-6.3 Astra / high |

This is the Code only cost/intelligence frontier; non-reasoning, max and xhigh are excluded. The benchmark is a selection heuristic, not a task-success guarantee. Claude Sonnet and Opus variants were benchmarked “with fallback”; do not assume the host reproduces that configuration or equate unsupported effort labels.
