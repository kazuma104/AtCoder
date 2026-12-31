import sys
from collections import Counter
input = sys.stdin.readline


def groups(N, count):
    # count 本の辺を読み、各都市の代表のリストを返す
    parent = list(range(N))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for _ in range(count):
        a, b = map(int, input().split())
        a, b = find(a - 1), find(b - 1)
        if a != b:
            parent[max(a, b)] = min(a, b)
    return [find(i) for i in range(N)]


N, K, L = map(int, input().split())
road = groups(N, K)
rail = groups(N, L)

pairs = list(zip(road, rail))
number = Counter(pairs)
print(*[number[p] for p in pairs])
