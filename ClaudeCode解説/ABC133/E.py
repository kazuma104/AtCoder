import sys
input = sys.stdin.readline

N, K = map(int, input().split())
degree = [0] * (N + 1)
for _ in range(N - 1):
    a, b = map(int, input().split())
    degree[a] += 1
    degree[b] += 1

MOD = 10**9 + 7
ans = K
for v in range(1, N + 1):
    if v == 1:
        children = degree[v]
        choices = K - 1
    else:
        children = degree[v] - 1  # 親を除く
        choices = K - 2
    for i in range(children):
        ans = ans * max(0, choices - i) % MOD
print(ans)
