import sys
input = sys.stdin.readline

N = int(input())
points = sorted(tuple(map(int, input().split())) for _ in range(N))
order = {y: i for i, y in enumerate(sorted(y for x, y in points), start=1)}
MOD = 998244353

power = [1] * (N + 1)  # 2 の累乗
for i in range(N):
    power[i + 1] = power[i] * 2 % MOD

tree = [0] * (N + 1)
ans = 0
for left, (x, y) in enumerate(points):  # left = 左にある点の数
    rank = order[y]
    a = 0  # 左下の点の数
    i = rank
    while i > 0:
        a += tree[i]
        i -= i & -i
    i = rank
    while i <= N:
        tree[i] += 1
        i += i & -i
    below = rank - 1
    b = left - a  # 左上
    c = below - a  # 右下
    d = N - 1 - left - c  # 右上
    ans += 2 * power[N - 1] - 1
    ans -= power[left] + power[N - 1 - left] + power[below] + power[N - 1 - below]
    ans += power[a] + power[b] + power[c] + power[d]
print(ans % MOD)
