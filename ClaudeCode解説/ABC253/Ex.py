def main():
    N, M = map(int, input().split())
    MOD = 998244353
    masks = []
    for _ in range(M):
        u, v = map(int, input().split())
        masks.append(1 << (u - 1) | 1 << (v - 1))
    FULL = 1 << N
    inside = [0] * FULL  # 両端が S の中にある辺の数
    for m in masks:
        inside[m] += 1
    for i in range(N):
        for s in range(FULL):
            if s >> i & 1:
                inside[s] += inside[s ^ (1 << i)]

    size = [bin(s).count("1") for s in range(FULL)]
    inv = [0] + [pow(i, MOD - 2, MOD) for i in range(1, N + 1)]
    tree = [0] * FULL
    forest = [[0] * N for _ in range(FULL)]
    forest[0][0] = 1
    for s in range(1, FULL):
        low = s & -s
        rest = s ^ low
        if rest == 0:
            tree[s] = 1
        else:
            total = 0
            t = (rest - 1) & rest  # low 以外で T に入れるもの
            while True:
                a = low | t
                b = s ^ a
                if tree[a] and tree[b]:
                    total += tree[a] * tree[b] % MOD * (inside[s] - inside[a] - inside[b])
                if t == 0:
                    break
                t = (t - 1) & rest
            tree[s] = total % MOD * inv[size[s] - 1] % MOD
        now = forest[s]
        t = rest
        while True:
            a = low | t
            x = tree[a]
            if x:
                e = size[a] - 1
                other = forest[s ^ a]
                for k in range(size[s ^ a] + 1):
                    if k < N and other[k]:
                        now[k + e] = (now[k + e] + x * other[k]) % MOD
            if t == 0:
                break
            t = (t - 1) & rest

    p = 1
    inv_m = pow(M, MOD - 2, MOD)
    for k in range(1, N):
        p = p * k % MOD * inv_m % MOD
        print(forest[FULL - 1][k] * p % MOD)


main()
