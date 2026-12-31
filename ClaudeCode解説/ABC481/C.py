import sys

ids = {}
for s in sys.stdin.read().split()[1:]:
    if s not in ids:
        ids[s] = len(ids) + 1
    print(ids[s])
