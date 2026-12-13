# Planning · Make a requirement observable

## When to use

Կիրառեք նախքան կոդ գրելը։ Եթե թիմակիցները տարբեր կերպ են հասկանում «հարմար» բառը, ընտրեք գործողություն, որի արդյունքը երկուսն էլ կարող են տեսնել։

## Reusable template

```text
Turn [rough idea] into a one-page brief for [users]. First identify
the one uncertainty that changes the design. Label assumptions. Include
one end-to-end workflow, first release, file map, numbered requirements,
a visible acceptance check per requirement, definition of done and
one deferred feature with an explicit trigger for reconsideration.
```

## Filled-in example

```text
Build a tracker for me and my teammate. We are Ani and Aram. We use
one lab computer at different times. Use Python and one local SQLite
file. Turn "easy handoff" into one observable command and specify
required fields. Include reassignment, progress and invalid input.
Give us a one-page brief with a file map and acceptance checks.
Defer one feature and say what evidence would bring it back.
```

## Check the output

1. Map each promised behavior to an input and a visible result.
2. Walk through two tasks. Transfer the second task, finish it and check the first.
3. Compare your brief with R1–R5 in the reference brief.

`list` հրամանի մեկ կանչով պետք է տեսնել ID-ն, պատասխանատուին, կարգավիճակն ու վերնագիրը։ Երկու առաջադրանքից մեկն ավարտելուց հետո `Team` տողում սպասում ենք `done = 1` և `total = 2`։ Եթե մասնակիցները սկսեն աշխատել տարբեր համակարգիչներով, վերանայեք ընդհանուր ֆայլի ենթադրությունը։

[Practice](../modules/03-project-brief/brief.md) · [Source register · REQ-01](../SOURCES.md) · [Prompt library](README.md)
