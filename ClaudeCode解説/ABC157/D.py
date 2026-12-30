import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())
parent = list(range(N + 1))
size = [1] * (N + 1)


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


minus = [1] * (N + 1)  # 引く人数（最初は自分の分）
for _ in range(M):
    a, b = map(int, input().split())
    minus[a] += 1
    minus[b] += 1
    a, b = find(a), find(b)
    if a != b:
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]

for _ in range(K):
    c, d = map(int, input().split())
    if find(c) == find(d):
        minus[c] += 1
        minus[d] += 1

print(*[size[find(i)] - minus[i] for i in range(1, N + 1)])
