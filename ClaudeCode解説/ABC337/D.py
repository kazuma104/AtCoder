H, W, K = map(int, input().split())
S = [input() for _ in range(H)]
INF = 10**9
best = INF


def check(line):
    global best
    x = dot = 0
    for i, c in enumerate(line):
        x += c == "x"
        dot += c == "."
        if i >= K:
            x -= line[i - K] == "x"
            dot -= line[i - K] == "."
        if i >= K - 1 and x == 0 and dot < best:
            best = dot


for row in S:
    check(row)
for column in zip(*S):
    check(column)
print(best if best < INF else -1)
