import sys
input = sys.stdin.readline

N, M = map(int, input().split())
bridges = [tuple(map(int, input().split())) for _ in range(M)]

parent = list(range(N + 1))
size = [1] * (N + 1)


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


ans = []
bad = N * (N - 1) // 2  # 行き来できない組の数
for a, b in reversed(bridges):
    ans.append(bad)  # この橋を作る前 = この橋が壊れた直後
    a, b = find(a), find(b)
    if a != b:
        bad -= size[a] * size[b]
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
print("\n".join(map(str, reversed(ans))))
