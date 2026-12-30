import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    U = data[2::2]
    V = data[3::2]
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for u, v in zip(U, V):
        parent[find(u)] = find(v)
    difference = [0] * (N + 1)  # 頂点の数 - 辺の数
    for v in range(1, N + 1):
        difference[find(v)] += 1
    for u in U:
        difference[find(u)] -= 1
    print("Yes" if not any(difference) else "No")


main()
