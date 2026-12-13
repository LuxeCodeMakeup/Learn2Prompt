# Check the input before the calculation

**Predict first.** Which row represents a missing reading, and which one is malformed?

```csv
4,after,,
4,after,
```

**Check from the course root.** Use [Project B’s reader](../../projects/materials-analysis/measurements.py) on three synthetic inputs. The third is a measured zero.

```sh
(cd projects/materials-analysis && python3 -B - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
from measurements import HEADER, load
with TemporaryDirectory() as folder:
    path = Path(folder) / "case.csv"
    for row in ("4,after,,", "4,after,", "4,after,0,1"):
        path.write_text(",".join(HEADER) + "\n" + row + "\n")
        try:
            print(load(path)["after"][4])
        except ValueError as error:
            print(error)
PY
)
```

**Observed output**

```text
None
line 2: expected four fields
Reading(stress=0.0, uncertainty=1.0)
```

**Reason.** Առաջին տողն ունի չորս դաշտ։ Լարման և անորոշության դաշտերը դատարկ են։ Երկրորդ տողն ունի ընդամենը երեք դաշտ։ Ծրագիրը մերժում է այն նախքան հաշվարկը։ Երրորդում զրոն չափման արդյունք է։

## Transfer to another reader

**CSV reader**-ը տողի դաշտերն առանձնացնող ծրագիր է։ Project B-ն օգտագործում է `csv.reader` և ստուգում դաշտերի քանակը։ Python-ի `csv.DictReader`-ը դաշտերը կապում է սյունակների անունների հետ։ Կարճ տողի բացակայող դաշտի համար այն լռելյայն տալիս է `None`։ Այդ դեպքում ստուգեք՝ տողն ունի՞ բոլոր դաշտերը։ [Source register · DATA-02](../../SOURCES.md)

**Merge**-ը երկու աղյուսակների տողերի միավորումն է ընդհանուր բանալիով։ Եթե մեկ այլ նախագծում օգտագործում եք `pandas.merge`, նշեք դիրքի սյունակը որպես բանալի։ `how="outer"` տարբերակը պահում է երկու կողմերի բոլոր դիրքերը։ `validate="one_to_one"` տարբերակը ստուգում է բանալիների եզակիությունը։ `indicator=True` ընտրանքը ցույց է տալիս գրառման աղբյուրը։ Մնում է առանձին ստուգել երկու չափումների առկայությունը։ [Source register · DATA-03](../../SOURCES.md)

[Input rules](../../projects/materials-analysis/data/README.md) · [Lesson](../../modules/06-debugging/README.md)
