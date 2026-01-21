# Topsis-Nandita-102303178

TOPSIS (Technique for Order of Preference by Similarity to Ideal Solution) implementation in Python for multi-criteria decision analysis.

---

## Description

TOPSIS is a multi-criteria decision-making (MCDM) method that ranks alternatives based on their distance from an ideal best and an ideal worst solution.

This project provides:
- A **command-line tool** 
- A **Python package uploaded to PyPI** 
- A **web-based service using Flask** 

---

## Installation

Package available on PyPI:  
(https://pypi.org/project/topsis-nandita-102303178/)

Install using pip:

```bash
python -m pip install topsis-nandita-102303178
```


## Usage

After installation, you can use the topsis command from anywhere in your terminal:
```bash
topsis <InputDataFile> <Weights> <Impacts> <OutputResultFileName>
```

## Example

```bash
topsis data.csv "1,1,1,2" "+,+,-,+" output.csv
```


## Input File Format

The input CSV file must follow this structure:

- First column: Names of alternatives (non-numeric)

- Remaining columns: Numeric values for each criterion

- Minimum columns: 3 (1 name column + at least 2 criteria)

### Example Input (`data.csv`)

```csv
Fund,P1,P2,P3,P4
M1,0.42,0.62,0.21,0.31
M2,0.35,0.57,0.25,0.28
M3,0.40,0.60,0.22,0.35
M4,0.38,0.59,0.23,0.30
```

## Weights Format

- Weights must be comma-separated

- Number of weights must equal number of criteria (P1–P4)
### Example
```txt
1,1,1,2
```
## Impacts Format

- Impacts must be comma-separated

- Each impact must be either:

+ → benefit criterion

- → cost criterion

### Example
```txt
+,+,-,+
```
## Output File Format

The output file is a CSV file containing:

- All original input columns

- Topsis Score

- Rank (1 = best alternative)

### Example Output (`output.csv`)
```csv
Fund,P1,P2,P3,P4,Topsis Score,Rank
M1,0.42,0.62,0.21,0.31,0.560441,2
M2,0.35,0.57,0.25,0.28,0.000000,4
M3,0.40,0.60,0.22,0.35,0.866180,1
M4,0.38,0.59,0.23,0.30,0.334327,3
```


