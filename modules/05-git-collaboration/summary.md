# Module 05 · Git field guide

| Action in this lab | Working tree | Index | Local history | Shared repository |
|---|---|---|---|---|
| Edit tracked file | New text | Same | Same | Same |
| `status`, `diff`, `show`, `log` | Read only | Read only | Same | Same |
| `add` | Same | Selected text | Same | Same |
| `restore --staged` | Same | Copy from HEAD | Same | Same |
| `switch -c` at HEAD | Same | Same | New branch at HEAD | Same |
| `commit` | Same | Matches commit | New commit | Same |
| `push` | Same | Same | No new commit | Update target branch |
| `fetch` | Same | Same | Update remote references | Same |
| Conflicted `merge` | Markers | Unresolved versions | HEAD stays | Same |
| Commit resolution | Agreed row | Agreed row | Two-parent commit | Same |
| Successful `revert` | Reversed edit | Matches result | New commit | Same |
| Open PR on GitHub | Same | Same | Same | Proposal recorded |
| Merge PR on GitHub | Same | Same | Same | Base updated |

## Review sequence

1. Check the branch, destination and `git status --short`. Exclude secrets and databases.
2. Use `git diff` for unstaged edits and `git diff --staged` for the next ordinary commit. Stage only intended files. Check the selected version.
3. Start a merge clean. If `UU` appears, inspect both sides. Agree on the facts, remove the markers, stage and test. To abandon an unfinished merge, use `git merge --abort`.
4. Inspect a bad commit by ID. Revert the selected change. Verify the later work, push to the approved destination and read the result from a second copy.
5. For a PR, compare `base...head`. Check the changed files and required reviews.

## Copy-ready prompt

```text
Review [base...head] and the attached log without editing. Keep [facts].
Name the exact file, changed line and offending commit. Give the smallest
correction and checks for the intended result and the work to preserve.
Separate observed output from predictions. Do not push or submit a PR.
```

[Lesson](README.md) · [Guided](../../exercises/05-G.md) · [Independent](../../exercises/05-I.md) · [Quiz](../../exercises/05-Q.md)
