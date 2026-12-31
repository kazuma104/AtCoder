import sys
input = sys.stdin.readline

N, M = map(int, input().split())
rules = [[] for _ in range(N + 1)]  # 右端ごとの条件
for _ in range(M):
    l, r, x = map(int, input().split())
    rules[r].append((l, x))

A = [0] * (N + 1)
tree = [0] * (N + 1)
total = 0  # 置いた 1 の数
free = []  # まだ 0 の場所
for r in range(1, N + 1):
    free.append(r)
    for l, x in rules[r]:
        before = 0  # l より左の 1 の数
        i = l - 1
        while i > 0:
            before += tree[i]
            i -= i & -i
        for _ in range(x - (total - before)):
            p = free.pop()  # 一番右の空き
            A[p] = 1
            total += 1
            while p <= N:
                tree[p] += 1
                p += p & -p
print(*A[1:])
