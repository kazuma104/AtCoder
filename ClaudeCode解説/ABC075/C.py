N, M = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(M)]


def is_connected(edge_list):
    parent = list(range(N + 1))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    groups = N
    for a, b in edge_list:
        a, b = find(a), find(b)
        if a != b:
            parent[a] = b
            groups -= 1
    return groups == 1


count = 0
for i in range(M):
    if not is_connected(edges[:i] + edges[i + 1:]):
        count += 1
print(count)
