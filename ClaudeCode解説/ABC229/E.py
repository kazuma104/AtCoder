import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)  # 番号の大きい隣だけ

parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = [0] * (N + 1)
count = 0
for i in range(N, 0, -1):
    ans[i] = count  # i まで消したとき（i+1 〜 N だけがある）
    count += 1
    for to in graph[i]:
        a, b = find(i), find(to)
        if a != b:
            parent[a] = b
            count -= 1
print("\n".join(map(str, ans[1:])))
