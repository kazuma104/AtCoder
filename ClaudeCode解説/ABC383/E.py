import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    edges = sorted(zip(data[5:3 + 3 * M:3], data[3:3 + 3 * M:3], data[4:3 + 3 * M:3]))
    rest = [0] * (N + 1)  # 余っている A の個数 − B の個数
    for a in data[3 + 3 * M:3 + 3 * M + K]:
        rest[a] += 1
    for b in data[3 + 3 * M + K:]:
        rest[b] -= 1
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    ans = 0
    for w, u, v in edges:
        u, v = find(u), find(v)
        if u == v:
            continue
        a, b = rest[u], rest[v]
        if a * b < 0:
            ans += min(abs(a), abs(b)) * w
        parent[u] = v
        rest[v] = a + b
    print(ans)


main()
