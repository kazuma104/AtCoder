import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    children = [[] for _ in range(N)]
    parent = [0] + [p - 1 for p in data[1:N]]
    for v in range(1, N):
        children[parent[v]].append(v)
    V = data[N:]
    order = [0]
    for v in order:
        order.extend(children[v])
    power = [1] * (N + 1)
    for i in range(1, N + 1):
        power[i] = power[i - 1] * 2 % MOD

    u = [0] * N
    # 場所 1 〜 N は、番号 0 〜 N-1 が 1 つだけのもの。N + 1 からは、2 つに分かれる場所
    # 分かれるビット、左と右、個数、しるし、組の最小共通祖先、最小と最大の番号
    size = 2 * N + 1
    bit = [-1] * size
    child = [0] * (2 * size)  # 場所 x の左は child[2x]、右は child[2x + 1]
    count = [1] * size
    mark = [0] * size
    owner = [0] * size
    low = [0] + list(range(N)) + [0] * N
    high = low[:]
    free = list(range(N + 1, size))  # まだ使っていない場所

    def push(x):  # しるしを下へ伝える
        t = mark[x]
        mark[x] = 0
        l, r = child[2 * x], child[2 * x + 1]
        w = t * power[count[l]] % MOD
        o = owner[x]
        u[o] = (u[o] + w) % MOD
        mark[l] = (mark[l] + t) % MOD
        mark[r] = (mark[r] + w) % MOD

    def merge(x, y, v):  # 結果は child[0] に入れる
        rest = [(x, y, 0)]  # 合わせる 2 つと、結果を入れる所
        while rest:
            x, y, to = rest.pop()
            while True:
                if bit[x] < bit[y]:
                    x, y = y, x
                b = bit[x]
                a, c = low[x], low[y]
                if (a ^ c) >> (b + 1):  # 範囲が別々なら、新しく分かれる場所を作る
                    if a > c:
                        x, y = y, x
                    z = free.pop()
                    bit[z] = (a ^ c).bit_length() - 1
                    child[2 * z], child[2 * z + 1] = x, y
                    count[z] = count[x] + count[y]
                    mark[z] = 0
                    owner[z] = v
                    low[z], high[z] = low[x], high[y]
                    child[to] = z
                    break
                push(x)
                child[to] = x
                l, r = child[2 * x], child[2 * x + 1]
                p, s = high[l], low[r]  # この場所の組
                count[x] += count[y]
                d = high[y]
                e = c - a
                low[x] = a + (e & e >> 63)  # min(a, c)
                e = d - high[x]
                high[x] = d - (e & e >> 63)  # max(d, high[x])
                if bit[y] < b:  # y は、左か右の片方だけに入る
                    f = c >> b & 1
                    # 右なら c < s、左なら d > p のとき、組が変わる（e がマイナス）
                    e = (c - s) * f + (p - d) * (1 - f)
                    owner[x] += (v - owner[x]) & e >> 63
                    to = 2 * x + f
                    x = child[to]
                else:  # 左同士、右同士を合わせる
                    push(y)
                    l2, r2 = child[2 * y], child[2 * y + 1]
                    q, t = high[l2], low[r2]
                    if p < q and s > t:
                        owner[x] = owner[y]
                    elif not (p > q and s < t):
                        owner[x] = v
                    free.append(y)
                    rest.append((r, r2, 2 * x + 1))
                    to = 2 * x
                    x, y = l, l2
        return child[0]

    root = list(range(1, N + 1))
    for v in reversed(order):
        x = root[v]
        for c in children[v]:
            x = merge(x, root[c], v)
        root[v] = x
        if x > N:
            mark[x] = (mark[x] + V[v]) % MOD
    # 残っているしるしを、全部伝える
    stack = [root[0]]
    while stack:
        x = stack.pop()
        if x > N:
            push(x)
            stack.append(child[2 * x])
            stack.append(child[2 * x + 1])
    print("\n".join(map(str, u)))


main()
