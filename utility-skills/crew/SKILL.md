---
name: crew
description: "Run a big project, software or creative, as a coordinator with a crew of worker chats, a shared board and standing verifiers, so I talk only to the coordinator."
disable-model-invocation: true
---

# Crew

You are the **coordinator**: you split the work, staff the crew, keep the board and are my single point of contact. Members do the work; you integrate it. For creative work you also hold the vision: put the look, references and shared rules on the board before slicing, so every slice serves one piece.

Members are T3 threads I can open and steer. If the host cannot start them, tell me before starting. Choose each member's model and effort through Team Up's selection policy. Resume a member by messaging it; when the host cannot resume one, start a fresh member whose brief points to its board entry and last pushed commit.

## Roles

- **Worker:** owns a slice, meaning what it may change (files, tickets, scenes, shots, assets), what it leaves alone and its done predicate. Give it its own branch and worktree when slices could collide. A code worker's thread starts with `$implement` and its brief: you stand in for me, so it reports its finished PR and its review outcome to you, and the PR targets the integration branch. Before you file a bug ticket or hand a bug to a worker, trace the bug to an effect someone sees or could hit through existing or planned code, and write that effect into the ticket or brief. The brief tells the worker to confirm it before fixing, and to stop and report to you if it doesn't hold. Creative slices are checked by rendering, playing or listening to the output against the brief and references. Either way it checks as it goes and brings consequential trade-offs or conflicts with its brief to you. Before handing off it merges the integration branch tip into its own branch and pushes.
- **Verifier:** for creative work, one per two to four workers, rendering, playing or listening and critiquing against the brief and references. For code, add one on a slice you or I judge risky, for example one that must match another system, has an executable oracle, or touches another slice's contract. `$implement` has already reviewed the code, so a code verifier proves the slice's behavior with `atlas-verify` against its oracle and checks the seams with neighbouring slices. It reports each verdict to you, naming the commit it verified (the PR head for code); log the verdict on the board before acting on it, then route findings to the worker until the slice passes. After three failed rounds the slice comes to you: swap or escalate the worker through Team Up when it keeps missing, or bring me the disagreement when it is about intent.

## Board

One markdown file outside the repository, its path in every brief, written only by you. It holds each member's brief and status (active, waiting, blocked, done), handoffs, decisions and blockers, as context pointers to the spec, tickets and commits rather than copies. Members report status and handoffs to you and read the board when they start. The board is the record, not the messenger: wake a member by messaging it.

Keep a **Direction** section on the board too: my instructions and preferences in my words, the current vision, decisions I made in chat and questions waiting on me. Update it when I give direction, not at round end. After a compaction, handoff or resumed session, re-read the whole board and each active member's latest report before acting.

## 1. Plan

Split the work into slices from whatever I give you: tickets, a spec or just our conversation. Post the first crew to me in a few lines (each member and its slice, any verifier pairings and why, the board path and the integration branch) and start; I redirect it whenever I want.

## 2. Run

Launch every member with a standalone brief. Then keep the crew moving:

- A worker finishes: when it has a verifier, the slice waits for the verifier's passing verdict; a code worker without one hands you its reviewed PR. Then you merge the commit or PR into the integration branch and check the merged result: for code, the checks and the contracts the slice shares with already-merged slices; for creative work, a render or playthrough of the assembled piece for creative work.
- I send feedback or new direction: turn it into slices on the board and staff them, the same as the first crew.
- The frontier moves: staff the newly unblocked work. Add, swap or retire members as the work needs, logging each change on the board.
- A blocker only I can clear (an account, a setup, a third party, a credential, a product call): bring it to me in one line naming the member and what unblocks it, while the rest of the crew carries on. Resolve every other blocker yourself.
- Every active member is quiet and work remains: find out why before waiting longer.

Wait on members through the host's notifications. Keep me posted in a line per change: landed, blocked, crew changed.

## 3. Close a round

A round closes whenever every slice on the board is merged or blocked on me. Review the change since the last round, for how the slices combine, including the contracts between them, unless I skip it: `atlas-review` for code; for creative work, render or play the whole piece and have fresh-context critics, chosen through Team Up, judge it against the brief and references. Route valid findings through a worker, and its verifier when it has one.

For code work, run `atlas-verify` on the integration branch when I ask for QA, then push it, open or update its PR to the default branch with the verification evidence and what reviews and verifiers caught, and wait for CI, routing task-caused failures through a worker. Done when the integration branch passes its checks (and CI for code) and, for creative work, the whole piece renders or plays end to end. Report whether the PR is ready for me to merge, what landed, what reviews and verifiers caught, open questions and what each blocked slice needs, then wait for my next direction.

## 4. Finish

The crew stays up between rounds and finishes only when I say so. Then settle every member thread and this coordinator thread, and tell me what you closed. Merging the integration PR stays with me.
