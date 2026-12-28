# Practical 13: Blocks World - state representation and validity check
def is_valid(on, table, clear):
    blocks = set(on) | set(on.values()) | set(table)
    below = list(on.values())
    if len(below) != len(set(below)):
        return False, "two blocks are on the same block"
    if set(on) & set(table):
        return False, "a block is on the table and on another block"
    if blocks - set(on) - set(table):
        return False, "a block is floating"
    for b in on:                      # every stack must end on the table
        seen = set()
        while b in on:
            if b in seen:
                return False, "cycle in stack"
            seen.add(b)
            b = on[b]
    if set(clear) != blocks - set(below):
        return False, "wrong 'clear' facts"
    return True, "valid state"

states = {
    "S1": ({"A": "B", "B": "C"}, ["C"], ["A"]),
    "S2": ({"A": "B", "B": "A"}, [], []),
    "S3": ({"A": "C", "B": "C"}, ["C"], ["A", "B"]),
}
for name, (on, table, clear) in states.items():
    print(name, "on:", on, "->", is_valid(on, table, clear))
