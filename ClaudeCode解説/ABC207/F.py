import sys
input = sys.stdin.readline

N = int(input())
MOD = 10**9 + 7
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                result[i + j] = (result[i + j] + x * y) % MOD
    return result


def add(a, b):
    if len(a) < len(b):
        a, b = b, a
    a = a[:]
    for i, y in enumerate(b):
        a[i] += y
    return a


parent = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            order.append(to)

f = [([1, 0], [0, 0], [0, 1]) for _ in range(N + 1)]
for c in reversed(order[1:]):
    v = parent[c]
    v0, v1, v2 = f[v]
    c0, c1, c2 = f[c]
    no_guard = add(c0, c1)
    # 最後に [0] + を付けると、個数が 1 増える
    new0 = multiply(v0, no_guard)
    new1 = add([0] + multiply(v0, c2)[:-1], multiply(v1, add(no_guard, c2)))
    new2 = multiply(v2, add([0] + c0[:-1], add(c1, c2)))
    f[v] = (new0, new1, new2)
    f[c] = None

for a, b, c in zip(*f[1]):
    print((a + b + c) % MOD)
