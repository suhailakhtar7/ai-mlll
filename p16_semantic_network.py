# Practical 16: Semantic network + Forward Chaining
facts = {("Tweety", "is_a", "Canary"), ("Canary", "is_a", "Bird"),
         ("Bird", "is_a", "Animal"), ("Bird", "has", "Wings"), ("Animal", "can", "Breathe")}

def forward_chain(facts):
    facts = set(facts)
    while True:
        new = set()
        for a, r1, b in facts:
            for c, r2, d in facts:
                if r1 == "is_a" and b == c:      # inheritance and transitivity
                    new.add((a, r2, d))
        new -= facts
        if not new:
            return facts
        for f in sorted(new):
            print("Inferred:", *f)
        facts |= new

kb = forward_chain(facts)
print("\nCan Tweety breathe?", ("Tweety", "can", "Breathe") in kb)
print("Does Tweety have wings?", ("Tweety", "has", "Wings") in kb)
