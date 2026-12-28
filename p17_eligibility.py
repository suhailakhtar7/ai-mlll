# Practical 17: Legal eligibility checker (simplified rules, India)
RULES = {
    "Voting": [("age 18+", lambda p: p["age"] >= 18), ("Indian citizen", lambda p: p["citizen"])],
    "Driving (geared)": [("age 18+", lambda p: p["age"] >= 18), ("medically fit", lambda p: p["fit"])],
    "Employment": [("age 18+", lambda p: p["age"] >= 18)],
}

def check(person):
    for service, rules in RULES.items():
        failed = [name for name, test in rules if not test(person)]
        print(f"  {service}: " + ("Eligible" if not failed else "Not eligible, needs " + ", ".join(failed)))

for p in [{"name": "Aman", "age": 22, "citizen": True, "fit": True},
          {"name": "Priya", "age": 16, "citizen": True, "fit": True}]:
    print(p["name"], p["age"])
    check(p)
