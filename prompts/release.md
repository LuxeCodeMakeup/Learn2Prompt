# Release · Rehearse a clean handoff

## When to use

Երբ թիմակիցը պետք է գործարկի նախագիծը, ստուգեք նրա կատարելիք քայլերը մաքուր պատճենում։ Գրանցեք նաև առաջին քայլը, որի համար պահանջվեց լրացուցիչ տեղեկություն։

## Reusable template

```text
Use a fresh copy of [project] as [recipient]. Follow only its README.
Record working directory, versions, commands, exit codes, observed files
and a result checked independently. Inspect the distribution for local
data and credentials without printing secrets. Give a release decision
with blockers, required access and recovery instructions. Stop before
publishing or changing permissions.
```

## Filled-in example

```text
Rehearse handoff of projects/materials-analysis to a reviewer with
read access and a writable local copy. Follow README.md in that copy.
Run both editions on the supplied synthetic CSV. Check one matched and
one missing position. Compare the report with the reference files.
List dependencies and test counts. Try an existing output directory.
Report whether earlier work was preserved and what the recipient needs.
```

## Check the output

1. Look for four starter tests and seven complete-edition tests.
2. Confirm six positions, five complete pairs and one absent delta at 4 mm.
3. Check that the second run protects the first output directory.

Հաշվետվության մեջ սինթետիկ տվյալների նշումը պետք է երևա նաև գծապատկերն առանձին բացելիս։ Նույն միջավայրում կրկնեք գործարկումը նոր պանակում։ Համեմատեք թվերը և առանցքների նշումները, եթե պատկերի ֆայլերը տարբերվում են։

[Practice](../projects/materials-analysis/README.md) · [Source register · SHIP-01, SHIP-02, SHIP-07](../SOURCES.md) · [Prompt library](README.md)
