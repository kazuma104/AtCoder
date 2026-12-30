import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
games = list(zip(data[2::2], data[3::2]))
pairs = set()
for p in games[0]:
    partner = None  # None は、だれでもよい
    for a, b in games:
        if a == p or b == p:
            continue
        if partner is None:
            partner = {a, b}
        else:
            partner &= {a, b}
    if partner is None:
        partner = range(1, N + 1)
    for q in partner:
        if q != p:
            pairs.add((min(p, q), max(p, q)))
print(len(pairs))
