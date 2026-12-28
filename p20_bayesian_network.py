# Practical 20: Burglary-Alarm Bayesian Network (inference by enumeration)
from itertools import product

P_B, P_E = 0.001, 0.002
P_A = {(1, 1): 0.95, (1, 0): 0.94, (0, 1): 0.29, (0, 0): 0.001}
P_J = {1: 0.90, 0: 0.05}
P_M = {1: 0.70, 0: 0.01}

def pr(p, v):
    return p if v else 1 - p

def joint(b, e, a, j, m):
    return pr(P_B, b) * pr(P_E, e) * pr(P_A[b, e], a) * pr(P_J[a], j) * pr(P_M[a], m)

def query(var, evidence):
    total = hit = 0
    for values in product([0, 1], repeat=5):
        world = dict(zip("BEAJM", values))
        if all(world[k] == v for k, v in evidence.items()):
            p = joint(*values)
            total += p
            hit += p * world[var]
    return hit / total

print(f"Joint P(J,M,A,~B,~E) = {joint(0, 0, 1, 1, 1):.6f}")
print(f"P(Burglary | John, Mary call)   = {query('B', {'J': 1, 'M': 1}):.4f}")
print(f"P(Earthquake | John, Mary call) = {query('E', {'J': 1, 'M': 1}):.4f}")
