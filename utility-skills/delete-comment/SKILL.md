---
name: delete-comment
description: "Sweep the code comments in a codebase or section: delete tautologies and stale notes, turn excuses into issues, move decisions into ADRs, then ratchet a lint ban."
disable-model-invocation: true
---

Take a look at every code comment in the scope I give you (the whole codebase if I don't).

Categorise each comment as:

- Tautology: simply repeats what is already visible from the code
- Excuse: many comments allow the agent to get away with a hacky implementation, which then gets propagated through the code
- Stale: references code or implementation information that is no longer relevant
- Decision Record: documents an important, non-obvious decision about the code

For each comment, take this action:

- Tautology/Stale: delete the comment
- Excuse: file an issue to fix the hacky implementation, then delete the comment (no tracker? keep it and tell me)
- Decision Record: move it into an ADR (`domain-modeling` format if the repo has none)

Comments tools read (lint/type directives, pragmas, license headers) are code, leave them. A comment that fits none of the four stays, and you tell me about it.

Once this is done:

- Create a lint rule banning comments for that scope
- Take a ratchet approach, assuming not all comments will be deleted this PR
- Estimate for me how many lines of code we'll shed by deleting all comments
