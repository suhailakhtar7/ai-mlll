# Practical 30: Rule-based loan approval with precision, recall, F1
# (monthly income, credit score, existing debt, actual decision)
data = [(60000, 780, 5000, 1), (25000, 600, 10000, 0), (45000, 720, 8000, 1), (80000, 650, 50000, 0),
        (35000, 710, 4000, 1), (20000, 750, 2000, 0), (55000, 690, 6000, 1), (70000, 800, 40000, 0),
        (32000, 705, 15000, 1), (40000, 730, 9000, 0)]

def approve(income, score, debt):
    return int(income >= 30000 and score >= 700 and debt / income < 0.4)

pairs = [(actual, approve(i, s, d)) for i, s, d, actual in data]
TP, FP, FN = pairs.count((1, 1)), pairs.count((0, 1)), pairs.count((1, 0))
precision = TP / (TP + FP)
recall = TP / (TP + FN)
f1 = 2 * precision * recall / (precision + recall)

print(f"TP={TP} FP={FP} FN={FN}")
print(f"Precision={precision:.2f}  Recall={recall:.2f}  F1={f1:.2f}")
