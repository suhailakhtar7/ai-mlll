# Practical 27: Exam performance prediction (logistic regression)
from sklearn.linear_model import LogisticRegression

# [attendance %, internal marks out of 30]
X = [[40, 8], [50, 10], [55, 12], [60, 11], [65, 18], [75, 20], [80, 22], [90, 27], [85, 25], [45, 15]]
y = [0, 0, 0, 0, 1, 1, 1, 1, 1, 0]

model = LogisticRegression(max_iter=1000).fit(X, y)
for s in [[82, 24], [48, 9], [68, 16]]:
    p = model.predict_proba([s])[0][1]
    print(f"Attendance={s[0]}%, Internal={s[1]} -> {'Pass' if p >= 0.5 else 'Fail'} (P(pass)={p:.2f})")
