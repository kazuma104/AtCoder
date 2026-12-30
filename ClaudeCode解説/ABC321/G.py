import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    MOD = 998244353
    red = [0] * N
    blue = [0] * N
    for x in data[2:2 + M]:
        red[x - 1] += 1
    for x in data[2 + M:]:
        blue[x - 1] += 1
    fact = [1] * (M + 1)
    for i in range(1, M + 1):
        fact[i] = fact[i - 1] * i % MOD
    size = 1 << N
    count = [0] * size  # 赤の個数
    diff = [0] * size  # 赤の個数 - 青の個数
    for s in range(1, size):
        low = s & -s
        i = low.bit_length() - 1
        count[s] = count[s ^ low] + red[i]
        diff[s] = diff[s ^ low] + red[i] - blue[i]
    # 赤と青が同じときの c!（違うときは 0）
    free = [fact[count[s]] if diff[s] == 0 else 0 for s in range(size)]
    conn = [0] * size
    total = 0
    for s in range(1, size):
        if diff[s]:
            continue
        low = s & -s
        rest = s ^ low
        x = free[s]
        # out = S - T。rest の空でない部分集合
        out = rest
        while out:
            if free[out]:
                x -= conn[s ^ out] * free[out] % MOD
            out = (out - 1) & rest
        conn[s] = x % MOD
        total += conn[s] * fact[M - count[s]] % MOD
    print(total % MOD * pow(fact[M], MOD - 2, MOD) % MOD)


main()
