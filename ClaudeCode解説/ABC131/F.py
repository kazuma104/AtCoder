import sys
input = sys.stdin.readline

SIZE = 10**5 + 1
parent = list(range(2 * SIZE))  # x はそのまま、y は SIZE を足した番号


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


N = int(input())
xs, ys = set(), set()
for _ in range(N):
    x, y = map(int, input().split())
    xs.add(x)
    ys.add(y + SIZE)
    a, b = find(x), find(y + SIZE)
    if a != b:
        parent[a] = b

count_x = [0] * (2 * SIZE)
count_y = [0] * (2 * SIZE)
for x in xs:
    count_x[find(x)] += 1
for y in ys:
    count_y[find(y)] += 1
print(sum(a * b for a, b in zip(count_x, count_y)) - N)
