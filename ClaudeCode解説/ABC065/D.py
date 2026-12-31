import sys
input = sys.stdin.readline

N = int(input())
points = [tuple(map(int, input().split())) for _ in range(N)]

# x の順、y の順で隣り合う街だけを候補にする
edges = []
for axis in (0, 1):
    order = sorted(range(N), key=lambda i: points[i][axis])
    for a, b in zip(order, order[1:]):
        edges.append((points[b][axis] - points[a][axis], a, b))
edges.sort()

parent = list(range(N))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


total = 0
for cost, a, b in edges:
    a, b = find(a), find(b)
    if a != b:
        parent[a] = b
        total += cost
print(total)
