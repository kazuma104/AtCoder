N, K = map(int, input().split())
S = [input() for _ in range(N)]
best = 0
for bits in range(1 << N):
    joined = "".join(S[i] for i in range(N) if bits >> i & 1)
    kinds = sum(joined.count(c) == K for c in "abcdefghijklmnopqrstuvwxyz")
    best = max(best, kinds)
print(best)
