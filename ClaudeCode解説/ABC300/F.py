N, M, K = map(int, input().split())
S = input()
P = [i for i, c in enumerate(S) if c == "x"]
c = len(P)
ans = 0
for i in range(c + 1):
    start = P[i - 1] + 1 if i > 0 else 0
    t = i + K
    if t >= c * M:
        end = N * M
    else:
        end = t // c * N + P[t % c]
    ans = max(ans, end - start)
print(ans)
