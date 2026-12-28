# Practical 22: Weather prediction with Naive Bayes on humidity & temperature
data = [("high","low","Rain"), ("high","mild","Rain"), ("high","low","Rain"), ("high","high","Rain"),
        ("normal","high","Sunny"), ("normal","mild","Sunny"), ("low","high","Sunny"), ("low","mild","Sunny"),
        ("high","high","Sunny"), ("normal","low","Rain")]

def predict(humidity, temp):
    scores = {}
    for label in ("Rain", "Sunny"):
        rows = [r for r in data if r[2] == label]
        p_h = (sum(r[0] == humidity for r in rows) + 1) / (len(rows) + 3)   # Laplace smoothing
        p_t = (sum(r[1] == temp for r in rows) + 1) / (len(rows) + 3)
        scores[label] = len(rows) / len(data) * p_h * p_t
    total = sum(scores.values())
    return {k: round(v / total, 3) for k, v in scores.items()}

for obs in [("high", "low"), ("low", "high"), ("normal", "mild")]:
    probs = predict(*obs)
    print(f"Humidity={obs[0]}, Temp={obs[1]} -> {max(probs, key=probs.get)} {probs}")
