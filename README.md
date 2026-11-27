# Data Science Journey

This repository documents my structured learning path to become a data scientist, from programming and mathematics fundamentals to machine learning algorithms and MLOps practices.

## Repository structure

The repository has one folder per week. Each folder contains the week's exercises and a notes file summarizing the concepts learned and the mistakes made along the way.

```
ds-journey/
├── semaine-01/
│   ├── exercices/
│   └── notes/
├── semaine-02/
│   ├── exercices/
│   └── notes/
└── README.md
```

## Running the exercises

Requirements: Python 3.11, in a conda environment.

From the repository root:
```bash
conda activate datascience
cd semaine-02/exercices
python exo09.py
```

Each exercise file ends with its own tests (`assert` statements). If all tests pass, the script prints a confirmation message.