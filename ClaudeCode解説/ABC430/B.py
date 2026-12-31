N, M = map(int, input().split())
S = [input() for _ in range(N)]
seen = set()
for i in range(N - M + 1):
    for j in range(N - M + 1):
        seen.add(tuple(r[j:j + M] for r in S[i:i + M]))
print(len(seen))
