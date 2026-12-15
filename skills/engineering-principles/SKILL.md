---
name: engineering-principles
description: "Use when building features or fixing bugs test-first, using red-green-refactor or integration tests; checking an implementation approach against official framework or library documentation; designing interfaces, ownership and module boundaries; or writing validation, retries, concurrent writes, migrations or a root-cause bug fix."
disable-model-invocation: false
metadata:
  short-description: Design first, test first or implement from official documentation.
---

# Engineering Principles

These methods guide how work is implemented. The caller owns task orchestration and delivery.

Select from the requested outcome and implementation context, honoring an explicit method choice. Read and follow each selected method before editing; combine methods when their needs apply.

| Method | When it applies | Read and follow |
| --- | --- | --- |
| Architect | An explicit Architect/design-first request, or a selected architectural decision about interfaces, ownership or module shape | [Architect](references/architect/architect.md) |
| TDD | Test-first feature or bug work, red-green-refactor, integration tests, or behavior with an agreed public Test Seam | [TDD](references/tdd/tdd.md) |
| Source-Driven Development | Implementation whose correctness depends on framework, library or API versions and their official documentation | [Source-Driven](references/source-driven/source-driven.md) |

Architect is selective; routine implementation does not require design exploration. For combined work, use Source-Driven to establish version-specific constraints, Architect to choose the implementation shape, and TDD to prove behavior through the agreed seam. Mechanical edits and version-independent work use normal project validation when no selected method applies.

## Principles

When the work meets one of these situations, read that principle and apply it alongside any selected method. Callers such as Team Up's Arena may also name a principle under `references/principles/` directly.

| Situation | Read and apply |
| --- | --- |
| Adding validation, error handling or framework adapters | [Boundary Discipline](references/principles/principle-boundary-discipline/principle-boundary-discipline.md) |
| Fixing a bug or adding a workaround | [Fix Root Causes](references/principles/principle-fix-root-causes/principle-fix-root-causes.md) |
| Retries, jobs, lifecycle steps or anything that may run twice | [Make Operations Idempotent](references/principles/principle-make-operations-idempotent/principle-make-operations-idempotent.md) |
| Concurrent actors writing one file, branch, key or object | [Separate Before Serializing Shared State](references/principles/principle-separate-before-serializing-shared-state/principle-separate-before-serializing-shared-state.md) |
| Fitting a new requirement into an existing design | [Redesign From First Principles](references/principles/principle-redesign-from-first-principles/principle-redesign-from-first-principles.md) |
| Sequencing an addition, refactor or rewrite | [Subtract Before You Add](references/principles/principle-subtract-before-you-add/principle-subtract-before-you-add.md) |
| Code a reader must trace through forwarding layers or shared mutable state | [Minimize Reader Load](references/principles/principle-minimize-reader-load/principle-minimize-reader-load.md) |
| A planned rewrite or migration | [Outcome-Oriented Execution](references/principles/principle-outcome-oriented-execution/principle-outcome-oriented-execution.md) |
| Writing the same correction or instruction a second time | [Encode Lessons in Structure](references/principles/principle-encode-lessons-in-structure/principle-encode-lessons-in-structure.md) |
