# Practical 21: Uncertain reasoning with certainty factors (MYCIN style)
RULES = [({"fever", "cough"}, "flu", 0.8),
         ({"body_ache"}, "flu", 0.5),
         ({"sneezing"}, "cold", 0.7),
         ({"cough"}, "cold", 0.4)]

def combine(a, b):          # for positive certainty factors
    return a + b * (1 - a)

def infer(evidence):
    result = {}
    for conditions, conclusion, rule_cf in RULES:
        if conditions <= evidence.keys():
            cf = min(evidence[c] for c in conditions) * rule_cf
            result[conclusion] = combine(result.get(conclusion, 0), cf)
    return result

patient = {"fever": 0.9, "cough": 0.7, "body_ache": 0.6, "sneezing": 0.3}
for disease, cf in sorted(infer(patient).items(), key=lambda x: -x[1]):
    print(f"{disease}: CF = {cf:.3f}")
