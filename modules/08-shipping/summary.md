# Module 08 · Release checklist

## Before sharing

1. Identify the reviewed version, recipient, intended action and working directory.
2. Include the README, source, tests, synthetic input and required dependency file. Exclude live databases, secrets, local environments and old working outputs.
3. Replay the README in a fresh copy. Record the interpreter, commands, exit codes and observed values. Verify a newly generated result.
4. Ask a teammate to repeat the steps without coaching. Record the first missing instruction. Fix it and repeat the check.
5. State the supported scope, help contact, known limits and last verified fallback.

| Reference run | Required observations |
|---|---|
| Project A | Python with `sqlite3`. Starter 4/4, solution 8/8. Shared local file. Team total 3, done 1. |
| Project B | Python 3.12. Install `requirements.txt` in a new virtual environment. Starter 4/4, solution 7/7. Six positions, five pairs. At 4 mm the difference stays blank. |

## Access and recovery

| Situation | Next action |
|---|---|
| Empty tracker | Check the absolute `--db` path before creating tasks. |
| Missing Matplotlib | Install with the same environment's Python. Rerun the report. |
| Existing report | Preserve it and choose another output path. |
| Private code review | Choose organization Read. A private personal collaborator can write. |
| Remote application | Check sign-in, role, action and team on the server. Test denial and read back the record. |
| Published secret | Notify the maintainer, revoke with the provider, replace as needed and check usage. |

## Copy-ready prompt

```text
Review [version] for [recipient and task]. Follow [README] in a clean
temporary copy. Record setup, test counts, exit codes and [saved result].
Flag undocumented dependencies or private files without exposing values.
Separate current behavior from proposed permissions. Give a release
decision, any checks you could not run and one recovery step. Do not publish.
```

Թիմակիցը պետք է կարողանա կրկնել այն գործողությունը, որը խոստացել եք։ Եթե ստուգել եք միայն տեղային տարբերակը, նշեք այդ սահմանը։ Առցանց գործարկումը պահանջում է իր առանձին փորձերը։

[Lesson](README.md) · [Guided](../../exercises/08-G.md) · [Independent](../../exercises/08-I.md) · [Quiz](../../exercises/08-Q.md)
