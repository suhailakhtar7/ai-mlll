# Practical 15: Resolution + Unification in First Order Logic
# Literal = (positive?, predicate, args). Variables start with '?'
import itertools

def walk(t, s):
    while t in s:
        t = s[t]
    return t

def unify(a, b, s):
    for x, y in zip(a, b):
        x, y = walk(x, s), walk(y, s)
        if x == y:
            continue
        if x.startswith("?"):
            s[x] = y
        elif y.startswith("?"):
            s[y] = x
        else:
            return None
    return s

def rename(clause, i):
    return [(p, n, tuple(a + str(i) if a.startswith("?") else a for a in args)) for p, n, args in clause]

def resolve(c1, c2):
    for l1 in c1:
        for l2 in c2:
            if l1[1] == l2[1] and l1[0] != l2[0]:
                s = unify(l1[2], l2[2], {})
                if s is None:
                    continue
                rest = [l for l in c1 if l != l1] + [l for l in c2 if l != l2]
                yield frozenset((p, n, tuple(walk(a, s) for a in args)) for p, n, args in rest)

def show(c):
    return " v ".join(("" if p else "~") + f"{n}({','.join(a)})" for p, n, a in c) or "EMPTY"

def prove(kb, negated_goal, limit=500):
    clauses = [frozenset(c) for c in kb + [negated_goal]]
    counter = itertools.count()
    i = 0
    while i < len(clauses) and len(clauses) < limit:
        for j in range(i):
            for r in resolve(rename(clauses[i], next(counter)), rename(clauses[j], next(counter))):
                if r not in clauses:
                    print(f"{show(clauses[i])}  +  {show(clauses[j])}  =>  {show(r)}")
                    clauses.append(r)
                if not r:
                    return True
        i += 1
    return False

# All men are mortal. Socrates is a man. Prove: Socrates is mortal.
kb = [[(False, "Man", ("?x",)), (True, "Mortal", ("?x",))],
      [(True, "Man", ("Socrates",))]]
print("Theorem proved:", prove(kb, [(False, "Mortal", ("Socrates",))]))
