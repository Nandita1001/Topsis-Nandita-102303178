import sys
import pandas as pd
import numpy as np
import os

def topsis(input_file, weights, impacts, output_file):
    data = pd.read_csv(input_file)

    if data.shape[1] < 3:
        raise Exception("not enough columns")

    values = data.iloc[:, 1:]

    if not np.issubdtype(values.dtypes.values[0], np.number):
        raise Exception("Columns from 2nd to last must be numeric")

    weights = list(map(float, weights.split(',')))
    impacts = impacts.split(',')

    if len(weights) != values.shape[1] or len(impacts) != values.shape[1]:
        raise Exception("input weights, impacts and columns must match")

    for i in impacts:
        if i not in ['+', '-']:
            raise Exception("Impacts must be either + or -")

    norm = values / np.sqrt((values ** 2).sum())
    weighted = norm * weights

    ideal_best = []
    ideal_worst = []

    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted.iloc[:, i].max())
            ideal_worst.append(weighted.iloc[:, i].min())
        else:
            ideal_best.append(weighted.iloc[:, i].min())
            ideal_worst.append(weighted.iloc[:, i].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    dist_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    dist_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    score = dist_worst / (dist_best + dist_worst)

    data['Topsis Score'] = score
    data['Rank'] = score.rank(ascending=False).astype(int)

    data.to_csv(output_file, index=False)
def main():
    if len(sys.argv) != 5:
        print("Usage: python topsis.py <InputFile> <Weights> <Impacts> <OutputFile>")
        sys.exit(1)

    input_file = sys.argv[1]
    weights = sys.argv[2]
    impacts = sys.argv[3]
    output_file = sys.argv[4]

    if not os.path.exists(input_file):
        print("File not found")
        sys.exit(1)

    try:
        topsis(input_file, weights, impacts, output_file)
        print("TOPSIS analysis completed")
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()

