# Materials analysis · Complete edition

## Setup, run and test

1. Open a POSIX shell in the parent `materials-analysis` directory. Use Python 3.12. Install the pinned dependencies.

   ```sh
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   ```

2. Choose a new output directory under an existing parent. The example writes three files.

   ```sh
   .venv/bin/python -m solution.analysis data/synthetic_stress.csv --out my-report
   .venv/bin/python -m unittest discover -s solution/tests -v
   ```

| File | Contents |
|---|---|
| `comparison.csv` | Sorted positions, both stress readings and signed differences in MPa. |
| `stress.png` | Individual measurements with uncertainties and a second panel of matched differences. |
| `interpretation.md` | Synthetic-data label, paired counts, mean signed change and missing positions. |

## Reading the figure

Վերևի կապույտ շրջանները ցույց են տալիս ջերմամշակումից առաջ տրված արժեքները, իսկ նարնջագույն քառակուսիները՝ հետո տրվածները։ Ուղղահայաց գծիկների երկարությունը ցույց է տալիս յուրաքանչյուր արժեքի համար սահմանված անորոշությունը։ Ներքևի կանաչ կետը նույն դիրքի երկու արժեքների տարբերությունն է։ Զրոյից ցածր կետը նշանակում է, որ վերջնական արժեքը փոքր է սկզբնականից։

Եթե որևէ փուլում դիրքը բացակայում է, կամ դրա արժեքը դատարկ է, ծրագիրը պահպանում է մյուս փուլի չափումը։ Միջինը հաշվում է միայն ամբողջական զույգերով։ Եթե ոչ մի զույգ չկա, հաշվետվությունը տալիս է զրո զույգ և բաց է թողնում միջինը։

[Implementation](analysis.py) · [Behavior tests](tests/test_analysis.py) · [Reviewed figure](../report/stress.png)
