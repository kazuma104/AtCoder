N, K = map(int, input().split())
P = [int(p) - 1 for p in input().split()]
ans = [-1] * N
for s in range(N):
    if ans[s] >= 0:
        continue
    cycle = [s]
    v = P[s]
    while v != s:
        cycle.append(v)
        v = P[v]
    L = len(cycle)
    step = pow(2, K, L)
    for i, v in enumerate(cycle):
        ans[v] = cycle[(i + step) % L] + 1
print(*ans)
