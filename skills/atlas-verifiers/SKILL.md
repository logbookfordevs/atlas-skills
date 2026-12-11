---
name: atlas-verifiers
description: "Choose, create or maintain reusable app and formal verifiers. Describe the problem; no method name is required."
disable-model-invocation: true
---

# Atlas Verifiers

Start from the user's problem and inspect the relevant project context. When the requested outcome clearly identifies a method, name it and proceed. When suitable approaches imply materially different outcomes, effort or assumptions, explain the relevant options in plain language, recommend one with a reason, and wait for the user's choice. Ask for facts only when they cannot be discovered from the project. Advice requests stay advisory.

Read the selected methods before planning or performing their work. Combine methods when each serves the selected outcome; reuse evidence.

| Method | Outcome | Read and follow |
| --- | --- | --- |
| App Driver | A reusable project skill for launching, signing in to and driving the real app, with evidence recipes and a feature map | [Project verifiers](references/project-verifiers.md), then [Create](references/create/create-verification-skill.md) or, when one exists, [Maintain](references/maintain/maintain-verification-skill.md) |
| Property Check | Reusable checks that a property holds in every case within stated bounds, with explicit tools, assumptions and code coverage | [Create](references/formal-create/formal-create.md) or, when checks exist, [Maintain](references/formal-maintain/formal-maintain.md) |

Each method creates a new asset or brings an existing one back in line with the code; choose by inspecting the project, not by asking. Maintaining property checks distinguishes verification drift from product bugs.

Both methods write verification assets. Property Check may introduce temporary defects to prove checks can fail; restore those experiments before handoff and preserve existing product changes. Product repairs require implementation authority. Keep each method's evidence and deliverable contract, including bounds, assumptions and unverified coverage.

Running QA, UI stress checks or performance measurements belongs to Atlas Verify. Reusable app-driving skills remain usable directly; they do not require a copied Atlas report engine.
