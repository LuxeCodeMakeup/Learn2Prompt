# Module 01 · One-page field guide

## Choose the mode

| If the task requires… | Start with… | Keep as evidence |
|---|---|---|
| An explanation | Chat and one small input | A prediction checked on a second input |
| A factual claim | The original source | Title, URL, section, exact passage and verdict |
| A rewrite | Chat with the full draft | Names, numbers and meaning checked against the original |
| A result from current data | The named file and a read or calculation | Input rows, units and an independent calculation |
| Current program behavior | The relevant code and a targeted run | Command, named test, result and exit code |
| A saved code change | Scoped edit access | Diff and a check of the changed behavior |

## Before accepting an answer

1. Name the claim in one sentence.
2. Identify its input and the action required to check it.
3. Ask for one piece of evidence you can inspect.
4. Repeat the check. Record what the evidence establishes.
5. If the evidence is unavailable, mark the claim `unverified`. If a passage compares different quantities, mark the attribution `unsupported by this passage`.

## Copy-ready prompt

```text
Check [claim] using [specific file or original source].
Return the exact input, the passage or command, the observed result,
and one conclusion limited to that evidence. If you predict a result,
label it "prediction". If you cannot perform the check, say what is missing.
```

**Two reminders.** Թեստի անունը և գործարկված թեստերի քանակը կապում են `OK` արդյունքը կոնկրետ ստուգման հետ։ Գիտական հոդվածում թվի շուրջ գրված բառերը ցույց են տալիս՝ ինչ մեծություններ են համեմատվել։

[Lesson](README.md) · [Guided exercise](../../exercises/01-G.md) · [Independent exercise](../../exercises/01-I.md) · [Quiz](../../exercises/01-Q.md)
