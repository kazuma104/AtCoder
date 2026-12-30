import sys

data = sys.stdin.buffer.read().split()
N, Q = int(data[0]), int(data[1])
C = data[2:2 + N]

asks = [[] for _ in range(N + 1)]  # 右端ごとの質問
for i in range(Q):
    l = int(data[2 + N + 2 * i])
    r = int(data[3 + N + 2 * i])
    asks[r].append((l, i))

tree = [0] * (N + 1)
last = [0] * (N + 1)  # 色ごとの、一番右の位置
kinds = 0  # 印の合計
ans = [0] * Q
for r in range(1, N + 1):
    c = int(C[r - 1])
    i = last[c]
    if i > 0:  # 前の印を外す
        while i <= N:
            tree[i] -= 1
            i += i & -i
    else:
        kinds += 1
    last[c] = r
    i = r
    while i <= N:
        tree[i] += 1
        i += i & -i
    for l, q in asks[r]:
        left = 0  # l より左の印の数
        i = l - 1
        while i > 0:
            left += tree[i]
            i -= i & -i
        ans[q] = kinds - left
print("\n".join(map(str, ans)))
