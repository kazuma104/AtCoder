N, M = map(int, input().split())
items = []
for _ in range(N):
    P, C, *F = map(int, input().split())
    items.append((P, set(F)))
ok = False
for p, f in items:
    for q, g in items:
        if p >= q and f <= g and (p > q or f != g):
            ok = True
print("Yes" if ok else "No")
