---
name: still-needed
description: Check whether an old thread's work is still needed before catching the user up.
---

# Still Needed

Get the user back into flow on an old thread with minimal cognitive load, or
show them that the work is no longer needed. Keep this check read-only: closing,
commenting, rebasing, pushing, cleanup and settling the thread become action
items the user decides.

## 1. Check if the work is still needed

Fetch latest `origin` and verify against live GitHub and the current default
branch:

- Was our PR already merged or closed?
- Does the problem still exist on the default branch (not fixed, removed, or
  obsoleted by newer architecture)?
- Is a core teammate already further along (merged fix or further-along open
  PR)?
- Is it still significant enough to deserve the user's attention?

Choose **DROP** only when the evidence is clear. Choose **CONTINUE** when the
work is still needed or when dropping is a borderline call.

## 2A. DROP — recommend closing out

Make the drop the first action item, with your pick and its evidence. Name the
PRs and issues this thread opened that would close, any teammate PR it would
defer to, and the task-started resources (dev servers, watchers, tunnels,
preview processes, temp databases or branches) that would stop by recorded
handle. Leave a teammate's PR out of anything that would close.

## 2B. CONTINUE — check it still fits

Check base-branch changes since divergence for conceptual conflicts (changed
APIs, invariants, or deleted/moved paths); a clean rebase does not prove the
implementation still fits. If the goal still holds but the implementation no
longer fits, name the smallest credible rewrite. Otherwise, when the branch is
behind, a rebase is an action item.

Open the reply with one sentence on what this work is and why it still
matters, since the user may not remember the thread. Then say where it's at:
the PR or issue, what's built, and the live CI and review state.
