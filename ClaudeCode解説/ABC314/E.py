N, M = map(int, input().split())
roulettes = []
for _ in range(N):
    c, p, *s = map(int, input().split())
    positive = [x for x in s if x > 0]
    roulettes.append((c * p, positive))
f = [0.0] * (M + 1)
for m in range(1, M + 1):
    f[m] = min(
        (cost + sum(f[m - x] for x in s if x < m)) / len(s) for cost, s in roulettes
    )
print(f"{f[M]:.15f}")
