# Practical 29: Accuracy from a confusion matrix
actual    = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]
predicted = [1, 1, 1, 0, 1, 0, 0, 1, 0, 0]

pairs = list(zip(actual, predicted))
TP, TN = pairs.count((1, 1)), pairs.count((0, 0))
FP, FN = pairs.count((0, 1)), pairs.count((1, 0))

print("              Pred +  Pred -")
print(f"Actual +      {TP:^6}  {FN:^6}")
print(f"Actual -      {FP:^6}  {TN:^6}")
print(f"\nTP={TP} TN={TN} FP={FP} FN={FN}")
print(f"Accuracy = {(TP + TN) / len(pairs):.2%}")
