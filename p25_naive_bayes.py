# Practical 25: Naive Bayes classifier (scikit-learn)
from sklearn.naive_bayes import GaussianNB

# features: [study hours, sleep hours]
X = [[1, 4], [2, 5], [2, 4], [3, 5], [5, 7], [6, 6], [7, 8], [8, 7]]
y = ["Fail"] * 4 + ["Pass"] * 4

model = GaussianNB().fit(X, y)
for sample in [[2, 6], [6, 7], [4, 6]]:
    probs = dict(zip(model.classes_.tolist(), model.predict_proba([sample])[0].round(3).tolist()))
    print(sample, "->", max(probs, key=probs.get), probs)
