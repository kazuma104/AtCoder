import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    MOD = 998244353
    group = list(range(N + 1))  # UnionFind
    size = [1] * (N + 1)
    parent = [0] * (N + 1)  # 木の親（根は 0）

    def find(v):
        while group[v] != v:
            group[v] = group[group[v]]
            v = group[v]
        return v

    out = []
    x = 0
    for q in range(2, 2 + 3 * Q, 3):
        k = 1 + x
        t = int(data[q]) * k % MOD % 2
        u = int(data[q + 1]) * k % MOD % N + 1
        v = int(data[q + 2]) * k % MOD % N + 1
        if t == 0:
            a, b = find(u), find(v)
            if size[a] > size[b]:
                a, b = b, a
                u, v = v, u
            group[a] = b
            size[b] += size[a]
            # u を根にする（道の上の親子を逆にする）
            before, now = v, u
            while now:
                parent[now], before, now = before, now, parent[now]
        else:
            pu, pv = parent[u], parent[v]
            if pu and pu == pv:
                x = pu
            elif pu and parent[pu] == v:
                x = pu
            elif pv and parent[pv] == u:
                x = pv
            else:
                x = 0
            out.append(x)
    print("\n".join(map(str, out)))


main()
