import sys
input = sys.stdin.readline

N, M, Q = map(int, input().split())
edges = []
for i in range(M + Q):
    a, b, c = map(int, input().split())
    edges.append((c, a, b, i - M))  # 質問の辺は番号が 0 以上
edges.sort()

parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = [""] * Q
for c, a, b, i in edges:
    a, b = find(a), find(b)
    if i < 0:
        parent[a] = b
    else:
        ans[i] = "Yes" if a != b else "No"
print("\n".join(ans))
