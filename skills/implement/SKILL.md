---
name: implement
description: Implement with your input on decisions, review the changes, and leave a PR ready for you to merge.
disable-model-invocation: true
---

Implement the work established in this conversation, spec, or ticket. Fetch supplied references before starting; if a reference or requirement is ambiguous, ask. Bring consequential trade-offs or conflicts with the ticket to me before proceeding.

Use `engineering-principles` and every method it selects for the work, with TDD at agreed test seams. Run focused checks as you go and complete relevant repository validation before review.

Use `team-up` when independent parts are worth running in parallel, or a part would benefit from fresh context. Integrate and verify the combined result yourself.

When done:

1. Use `atlas-review` unless I explicitly skip review. Fix valid findings within scope and verify the fixes.
2. When I ask for QA or verification, use `atlas-verify` on the reviewed change. Fix task-caused failures and re-verify.
3. Create or reuse the task's branch, commit, and push.
4. Open or update the PR with verification evidence.
5. Wait for CI; fix task-caused failures, verify, and push.
6. Share review and QA outcomes, ready for me to merge, or explain remaining blockers.
