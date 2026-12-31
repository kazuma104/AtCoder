import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    MOD = 998244353
    parent = [0, 0] + data[2:1 + N]
    A = [0] + data[1 + N:1 + 2 * N]
    size = [1] * (N + 1)
    heavy = [0] * (N + 1)
    for v in range(N, 1, -1):
        p = parent[v]
        size[p] += size[v]
        if heavy[p] == 0 or size[v] > size[heavy[p]]:
            heavy[p] = v
    # 軽い子の積のセグメント木。頂点 p の木は、番号 l_start[p] から
    light = [0] * (N + 1)  # 軽い子の個数
    leaf = [0] * (N + 1)  # v が軽い子のとき、親の木の中での番号
    for v in range(2, N + 1):
        p = parent[v]
        if heavy[p] != v:
            leaf[v] = light[p]
            light[p] += 1
    l_start = [0] * (N + 2)
    for v in range(1, N + 1):
        l_start[v + 1] = l_start[v] + 2 * light[v]
    L = [1] * (l_start[N + 1] + 2)
    for v in range(2, N + 1):
        if heavy[parent[v]] != v:
            leaf[v] += light[parent[v]]
    # 重い子の道のセグメント木
    top = [0] * (N + 1)
    place = [0] * (N + 1)  # 道の上での番号 + 木の大きさ
    start = [0] * (N + 1)  # 道の木の始まり（top ごと）
    mul = []
    add = []
    chains = []
    for v in range(1, N + 1):
        if v > 1 and heavy[parent[v]] == v:
            continue
        chain = []
        u = v
        while u:
            chain.append(u)
            u = heavy[u]
        n = 1
        while n < len(chain):
            n *= 2
        start[v] = len(mul)
        mul += [1] * (2 * n)
        add += [0] * (2 * n)
        for i, u in enumerate(chain):
            top[u] = v
            place[u] = n + i
        chains.append((v, chain, n))

    def product(v):  # 軽い子の積
        return L[l_start[v] + 1] if light[v] else 1

    # 番号の大きい道から計算する（子の番号は親より大きい）
    for v, chain, n in reversed(chains):
        for u in reversed(chain):
            s, c = l_start[u], light[u]
            for i in range(c - 1, 0, -1):
                L[s + i] = L[s + 2 * i] * L[s + 2 * i + 1] % MOD
        s = start[v]
        for i, u in enumerate(chain):
            mul[s + n + i] = product(u) if heavy[u] else 0
            add[s + n + i] = A[u]
        for i in range(n - 1, 0, -1):
            l, r = s + 2 * i, s + 2 * i + 1
            mul[s + i] = mul[l] * mul[r] % MOD
            add[s + i] = (add[l] + mul[l] * add[r]) % MOD
        if v > 1:
            L[l_start[parent[v]] + leaf[v]] = add[s + 1]

    out = []
    for q in range(1 + 2 * N, 1 + 2 * N + 2 * Q, 2):
        v, x = data[q], data[q + 1]
        s = start[top[v]]
        add[s + place[v]] = x
        while True:
            # 道の木を直す
            i = place[v] >> 1
            while i:
                l, r = s + 2 * i, s + 2 * i + 1
                mul[s + i] = mul[l] * mul[r] % MOD
                add[s + i] = (add[l] + mul[l] * add[r]) % MOD
                i >>= 1
            t = top[v]
            if t == 1:
                break
            # 親の、軽い子の積を直す
            p = parent[t]
            b = l_start[p]
            i = leaf[t]
            L[b + i] = add[s + 1]
            i >>= 1
            while i:
                L[b + i] = L[b + 2 * i] * L[b + 2 * i + 1] % MOD
                i >>= 1
            v = p
            s = start[top[v]]
            mul[s + place[v]] = L[b + 1]
        out.append(add[start[1] + 1])
    print("\n".join(map(str, out)))


main()
