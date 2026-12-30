import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
parent = list(range(N + 1))
top = [[v] for v in range(N + 1)]


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


for _ in range(Q):
    t, a, b = map(int, input().split())
    if t == 1:
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a
            top[a] = sorted(top[a] + top[b], reverse=True)[:10]
            top[b] = []
    else:
        best = top[find(a)]
        print(best[b - 1] if b <= len(best) else -1)
