import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    edges = list(zip(data[2::3], data[3::3], data[4::3]))
    ans = 0
    for b in range(29, -1, -1):
        parent = list(range(N + 1))

        def find(v):
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            return v

        for u, v, w in edges:
            if not w >> b & 1:
                u, v = find(u), find(v)
                if u != v:
                    parent[u] = v
        if find(1) == find(N):
            edges = [e for e in edges if not e[2] >> b & 1]
        else:
            ans |= 1 << b
    print(ans)


main()
