# Learning · Predict before running

## When to use

Երբ հրամանն աշխատում է, բայց դեռ դժվարանում եք կանխատեսել դրա ազդեցությունը, փորձեք փոխել մի պայման։ Նախ գրեք ձեր կանխատեսումը։ Հետո բացեք արդյունքը։

## Reusable template

```text
Teach me [concept] using [case]. I know [prerequisites].
Start with an everyday explanation and two tiny inputs that differ in
one way. Ask me to predict [observable]. Wait for my answer. Then show
a command I can run, its expected output and a counterexample. Explain
how I can distinguish a misunderstanding from a setup error.
```

## Filled-in example

```text
Teach me SQLite persistence. I know Python lists and basic SQL.
Use the reviewed Module 04 scaffold. Compare two CLI calls that share
one file with two calls that use different fresh paths. Add Draft for
Ani in the first call and list tasks in the second. Ask me to predict
the two lists. Wait, then give the exact commands and expected rows.
Use temporary files and explain a successful but empty list.
```

## Check the output

1. Check that only the file path changes between the two reads.
2. From the course root, run the following commands.

```sh
app=modules/04-coding-agent/scaffold/tracker.py
lab=$(mktemp -d)
python3 "$app" --db "$lab/a.db" add Draft --owner Ani
python3 "$app" --db "$lab/a.db" list
python3 "$app" --db "$lab/b.db" list
```

Առաջին ցուցակում տեսնում եք `1 / Ani / todo / Draft`։ Երկրորդում կան միայն սյունակների անունները։ Ճիշտ բացատրությունը միևնույն ֆայլը կապում է տվյալը հաջորդ գործարկման ժամանակ նորից գտնելու հնարավորության հետ։

[Practice](../modules/04-coding-agent/README.md) · [Source register · DB-01](../SOURCES.md) · [Prompt library](README.md)
