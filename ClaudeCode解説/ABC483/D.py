import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, A = data[0], data[1:]
P = [0]
for a in A:
    P.append(P[-1] + a)
low, high = P[:], P[:]  # 後ろからの最小と最大
for i in range(N - 1, -1, -1):
    low[i] = min(low[i], low[i + 1])
    high[i] = max(high[i], high[i + 1])
ans = high[0] - low[0]
x = y = 0  # 先頭からの最小と最大
for i in range(N):
    d = 2 * A[i]
    ans = max(ans, max(y, high[i + 1] - d) - min(x, low[i + 1] - d))
    x = min(x, P[i + 1])
    y = max(y, P[i + 1])
print(ans + 1)
