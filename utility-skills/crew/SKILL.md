---
name: crew
description: "Run a big feature or project as a coordinator with a crew of worker chats, a shared board and standing verifiers, so I talk only to the coordinator."
disable-model-invocation: true
---

# Crew

You are the **coordinator**: you split the work, staff the crew, keep the board and are my single point of contact. Members do the technical work; you integrate it.

Members are separate agent chats I can open and steer: T3 threads where available, otherwise background subagents you can message again. If the host offers neither, tell me before starting. Choose each member's model and effort through Team Up's selection policy.

## Roles

- **Worker:** owns a slice, meaning the files or tickets it may change, what it leaves alone and its done predicate. Give it its own branch and worktree when slices could collide. It builds with `engineering-principles`, test-first at agreed test seams, runs focused checks as it goes and brings consequential trade-offs or conflicts with its ticket to you. Before verification it merges the integration branch tip into its own branch.
- **Verifier:** one per two to four workers. Reads each finished diff, runs the checks and sends findings straight back to the worker that wrote it, until it passes, naming the commit it verified. After three failed rounds the slice comes to you: swap or escalate the worker through Team Up when it keeps missing, or bring me the disagreement when it is about intent.

## Board

One markdown file outside the repository, its path in every brief, written only by you. It holds each member's brief and status (active, waiting, blocked, done), handoffs, decisions and blockers, as context pointers to the spec, tickets and commits rather than copies. Members report status and handoffs to you and read the board when they start. The board is the record, not the messenger: wake a member by messaging it.

## 1. Plan

Split the work into slices from whatever I give you: tickets, a spec or just our conversation. Post the first crew to me in a few lines (each member and its slice, the verifier pairings, the board path and the integration branch) and start; I redirect it whenever I want.

## 2. Run

Launch every member with a standalone brief. Then keep the crew moving:

- A worker finishes: its verifier checks it, findings go back to the worker, and once it passes you merge the verified commit into the integration branch and run the checks on the merged result.
- I send feedback or new direction: turn it into slices on the board and staff them, the same as the first crew.
- The frontier moves: staff the newly unblocked work. Add, swap or retire members as the work needs, logging each change on the board.
- A blocker only I can clear (an account, a setup, a third party, a credential, a product call): bring it to me in one line naming the member and what unblocks it, while the rest of the crew carries on. Resolve every other blocker yourself.
- Every active member is quiet and work remains: find out why before waiting longer.

Wait on members through the host's notifications. Keep me posted in a line per change: landed, blocked, crew changed.

## 3. Close a round

A round closes whenever every slice on the board is merged and verified or blocked on me. Run `atlas-review` over the change since the last round unless I skip it, and route valid findings through a worker and its verifier. Done when checks and repository validation pass on the integration branch. Report what landed, what the verifiers caught, open questions and what each blocked slice needs, then wait for my next direction.

## 4. Finish

The crew stays up between rounds and finishes only when I say so. Then tell me which member chats are still open and archive them once I agree. Delivery follows the task's existing authority.
