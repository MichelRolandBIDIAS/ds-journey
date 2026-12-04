# Project 01: Meter Reading Round Inventory

## Business problem

During a reading round, a technician records the consumption of a client's electricity meters. This project compares the recorded readings with the list of expected meters, and assigns a status to each meter. These statuses help target the necessary actions: a new visit, a data-entry correction, or the resolution of a duplicate reading.

## Structure

```
projets/
└── projet-01-inventaire/
    ├── data/           # test datasets (CSV files)
    ├── lecture.py      # reads and validates the readings file
    ├── compteur.py     # Compteur class: a meter's readings and calculations
    ├── controles.py    # generic set-based functions
    ├── inventaire.py   # Inventaire class: combines the modules and applies business rules
    ├── tests.py        # project tests
    └── README.md
```

## Running the tests

Requirements: Python 3.11, conda environment `datascience`.

From the repository root:
```bash
conda activate datascience
cd projets/projet-01-inventaire
python tests.py
```
If all tests pass, the script prints "Tous les tests passent".

## Business rules

**Rejected lines.** A line is rejected, with the reason recorded, if:
- the month is empty or unreadable;
- the consumption is empty or unreadable.

Meter numbers are normalized: surrounding spaces are removed and letters are converted to uppercase.

**Negative consumption.** Negative values are read and kept, but excluded from the total consumption.

**Duplicates.** Two readings for the same meter in the same month form a duplicate. Since there is no way to know which value is correct, neither is kept, and the duplicate is reported.

**Diagnosis.** Each expected meter receives a status, assigned in this order of priority:
1. **relevé** (read): at least one valid reading;
2. **relevé invalide** (invalid reading): only rejected lines;
3. **relevé en double** (duplicate reading): only duplicate readings;
4. **non relevé** (not read): no line in the file.