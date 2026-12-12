# Project B · Materials-science analysis

Նույն թիթեղի վեց դիրքի համար տրված են ուսումնական, սինթետիկ տվյալներ։ Ծրագիրը համեմատում է մեխանիկական լարումը ջերմամշակումից առաջ և հետո։ Դիրքը չափվում է միլիմետրերով (mm), իսկ լարումը՝ մեգապասկալներով (MPa)։

![Synthetic residual stress before and after heat treatment, with paired changes by position](report/stress.png)

## Review the result

2 mm դիրքում սկզբնական լարումը 132 MPa է, իսկ վերջնականը՝ 102 MPa։ Փոփոխությունը 102 − 132 = −30 MPa է։ 4 mm դիրքի վերջնական չափումը բացակայում է։ Աղյուսակում պահպանվում է սկզբնական արժեքը՝ 115 MPa, և տարբերության վանդակը մնում է դատարկ։

[Raw CSV](data/synthetic_stress.csv) · [Data dictionary and provenance](data/README.md) · [Comparison CSV](report/comparison.csv) · [Interpretation](report/interpretation.md)

## Run from a clean copy

Use Python 3.12 and a POSIX shell in the `materials-analysis` directory. The starter uses the standard library. The complete edition uses Matplotlib to produce the PNG.

1. Run the starter and its validation tests.

   ```sh
   python3 -m starter.analysis data/synthetic_stress.csv
   python3 -m unittest discover -s starter/tests -v
   ```

2. Set up the complete edition in a virtual environment.

   ```sh
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   ```

3. Generate the report in a new directory and run the behavior tests.

   ```sh
   .venv/bin/python -m solution.analysis data/synthetic_stress.csv --out my-report
   .venv/bin/python -m unittest discover -s solution/tests -v
   ```

   Expected output includes `6 positions, 5 matched pairs`. Open `my-report/stress.png`. Use a new output path for each run.

[Starter](starter/README.md) · [Complete edition](solution/README.md) · [Prompt and change record](prompt-trace.md) · [Verification](evidence/verification.md)
