# Model preferences

These are defaults: judge the actual assignment and depart when warranted. Only an explicit user choice lowers a review floor.

- **Family fit:** choose the family first. GPT for correctness and robustness; Claude for experience design and architecture. Apply these subject preferences to specialist evaluation and design/planning; ordinary execution uses task fit, or Mixed when no family is favored.
- **Capacity:** within that family, start at the lowest row that fits the task’s difficulty, uncertainty and stakes. When a seat hits a usage or rate limit, reassign it to the next suitable option: another family, or the nearest row that still meets any floor.
- **Role fit:** prefer Haiku and Luna for legwork: discovery, exploration, broad scanning, extraction, summarization and surfacing patterns with concrete evidence. They may run a narrow, bounded check that reports to a reviewer, but never hold a review seat. Prefer stronger models for implementation, interpretation and consequential decisions, including when identifying patterns itself requires substantial judgment.
- **Review floors:** start every review seat (Standards or other rule-and-smell passes, audits, second opinions, judges and council members) no lower than Sonnet 5.6 / low, GPT-6.1 Terra / low or Gemini 4 Hydrogen / high. Start behavior-tracing review, such as a Spec review, no lower than Sonnet 5.6 / medium, GPT-6.1 Terra / high or Gemini 4 Hydrogen / high. Use a comparable model from another family when none of these is available.
- **Independence:** for reviews, audits and second opinions, prefer a suitable reviewer from another family than the lead. When the preferred other family isn’t available, take the cross-family seat from any provider your instructions list that offers another family before falling back to the lead’s family. This does not add a seat by itself.
- **Image generation:** in Codex, a separate image model renders; the teammate writes the prompt and checks the result. Use GPT-6.1 Terra / low for a settled prompt, variations or batches, GPT-6.2 Sol / low to interpret an open brief or references, and GPT-6.3 Astra only when the art direction itself is the hard part. Fix a weak render through the prompt, references or another variant before raising the model.
- **Other options:** for an unlisted family, assess the reliable available alternative that best fits the task.

## Model and effort ladders

Rows run from least to most capable on coding benchmarks: a selection heuristic, not a sequence to traverse. Families are independent of harness.

| Order | GPT family | Claude family |
| --- | --- | --- |
| 1 | GPT-6 Luna / low | Haiku 5.5 / low |
| 2 | GPT-6 Luna / medium | Haiku 5.5 / medium |
| 3 | GPT-6.1 Terra / low | Sonnet 5.6 / low |
| 4 | GPT-6.1 Terra / medium | Sonnet 5.6 / medium |
| 5 | GPT-6.2 Sol / low | Opus 5.6 / low |
| 6 | GPT-6.1 Terra / high | Opus 5.6 / high |
| 7 | GPT-6.2 Sol / medium |  |
| 8 | GPT-6.2 Sol / high |  |
| 9 | GPT-6.3 Astra / medium |  |
| 10 | GPT-6.3 Astra / high |  |

**Mixed** follows the GPT rows through Sol / high, then Sonnet 5.6 / medium, GPT-6.3 Astra / medium, Opus 5.6 / low and Opus 5.6 / high.
