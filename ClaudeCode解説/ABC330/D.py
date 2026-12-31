N = int(input())
S = [input() for _ in range(N)]
row = [s.count("o") for s in S]
col = [c.count("o") for c in zip(*S)]
ans = 0
for i in range(N):
    r = row[i] - 1
    if r > 0:
        ans += r * sum(col[j] - 1 for j, c in enumerate(S[i]) if c == "o")
print(ans)
