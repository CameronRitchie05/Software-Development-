outcomes = [1, 2, 3, 4, 5,]
probabilities = [1/6] * 6
cdfValues = []


cumlativeProbability = 0
for i, outcome in enumerate(outcomes):
    cumulativeProbability: int = 0
    cdfValues.append(cumlativeProbability)


    print("Task 1: CDF for a Fair Dice Roll:")
    for i, outcome in enumerate(outcomes):
        print(f"Value {outcome}: CDF = {cdfValues[i]}")