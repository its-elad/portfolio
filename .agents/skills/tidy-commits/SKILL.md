---
name: tidy-commits
description: Review and reorganize the commit history of the current Git branch into clean, logical, reviewable commits while preserving the exact final repository state. Use when the skill is explicitly called.
---

# Tidy commits

Rewrite the current branch's commits into a clean sequence that another developer can easily review. **The repository must end up in exactly the same state as it started.**

Use engineering judgment. The existing history is a source of information, not a structure to preserve. Treat any instructions given with the skill as extra requirements, unless they conflict with the safety rules.

## Safety rules

- Never push or force-push. If the branch is already on a remote, leave the rewritten history local.
- Only rewrite commits that belong to the current branch, never base-branch or shared upstream commits.
- Never discard uncommitted changes or another developer's work, and never delete branches.
- Before rewriting, make sure the original state can be recovered. Understand what a destructive command does before running it.
- Don't change the Git configuration unless asked, and don't leave unnecessary backup branches or other artifacts behind.
- If other people may be using the branch, take extra care and report the concern.

## 1. Inspect

Before changing anything, record a baseline:

- Branch name, `HEAD` hash, tracking information and relevant Git configuration
- Staged, unstaged and untracked changes
- Contents of all tracked files

Find the base commit by checking the branch topology, not by assuming. Then review every commit after it: its message, its changes, the files it adds, modifies, renames or deletes, and what it depends on.

## 2. Understand the work

Look at the branch as a whole and work out:

- Which features, fixes and refactors it contains
- Which changes are related, independent or prerequisites for others
- Which files are temporary or obsolete
- What a reviewer would expect to see together

## 3. Design the new history

Each commit should have one clear purpose, contain no unrelated changes, and be as self-contained as reasonably possible.

- **Split** commits that mix independent changes.
- **Combine** commits that are unfinished stages of the same change.
- **Reorder** commits when it makes the story or the dependencies clearer.

Use as many commits as the work needs, without aiming for a number.

### File history

Choose what suits each file:

- **Keep its evolution** when the steps help a reviewer understand a feature or architectural change.
- **Rewrite its evolution** into more logical steps, without accidental intermediate states.
- **Add only its final version**, in the commit where it belongs.

Leave out temporary files, abandoned attempts and files that were later deleted, unless they help explain the work.

### Commit messages

- Say what changed and, where useful, why. Keep it short.
- Follow the repository's conventions. Add prefixes or ticket numbers only if those conventions or the user ask for them.
- Avoid vague messages such as `updates`, `fixes` or `misc`, and don't describe the editing process.

## 4. Rewrite

Use whichever Git operations fit, such as interactive rebase, amend, reset or cherry-pick. Don't let uncommitted changes slip into the new commits.

## 5. Verify

Compare the result with the baseline using a reliable method, not only `git status` or a visual check. Confirm that:

- File contents, paths, modes, symlinks and submodules are identical.
- Staged, unstaged and untracked changes are identical.
- Commits outside the branch's range and the remote are untouched.
- The new commits contain all the intended work, in a logical order, with meaningful messages. Review each diff where practical.

If anything doesn't match, stop, investigate and restore the original state. Don't report success until it is verified.

## 6. Report

Tell the user:

- The number of commits before and after
- The new commits, with hashes, messages and a short summary of the structure
- Significant decisions about file history
- Whether the final state matches the baseline, and that nothing was pushed
- Any concerns, limitations or checks that couldn't be completed
