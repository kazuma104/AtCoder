import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 1))
    size = [1] * (N + 1)
    black = [0] * (N + 1)  # つながった部分の、黒の個数
    color = [0] * (N + 1)

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    out = []
    p = 2
    for _ in range(Q):
        kind = data[p]
        v = find(data[p + 1])
        if kind == 1:
            u = find(data[p + 2])
            p += 3
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                black[u] += black[v]
        elif kind == 2:
            x = data[p + 1]
            p += 2
            black[v] += -1 if color[x] else 1
            color[x] ^= 1
        else:
            p += 2
            out.append("Yes" if black[v] else "No")
    print("\n".join(out))


main()
