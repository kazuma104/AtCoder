def main():
    N, M = map(int, input().split())
    MOD = 998244353
    near = [0] * N
    for _ in range(M):
        a, b = map(int, input().split())
        near[a - 1] |= 1 << (b - 1)
        near[b - 1] |= 1 << (a - 1)

    FULL = 1 << N
    all_ = [1] * FULL
    connected = [0] * FULL
    for s in range(1, FULL):
        low = s & -s
        rest = s ^ low
        edges = bin(near[low.bit_length() - 1] & rest).count("1")
        all_[s] = all_[rest] * pow(2, edges, MOD) % MOD
        total = 0
        out = rest  # 連結成分に入らない頂点の集合（空でない）
        while out:
            total += connected[s ^ out] * all_[out] % MOD
            out = (out - 1) & rest
        connected[s] = (all_[s] - total) % MOD

    ans = [0] * N
    for s in range(1, FULL, 2):  # 頂点 1 を含む集合
        ways = connected[s] * all_[FULL - 1 - s] % MOD
        for k in range(1, N):
            if s >> k & 1:
                ans[k] += ways
    for k in range(1, N):
        print(ans[k] % MOD)


main()
