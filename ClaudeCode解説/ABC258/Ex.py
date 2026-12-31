def main():
    N, S = map(int, input().split())
    A = list(map(int, input().split()))
    MOD = 998244353
    # 1, 2, 4, ... 回分の行列 (p q / r s)
    powers = [(1, 1, 1, 0)]
    for _ in range(60):
        p, q, r, s = powers[-1]
        powers.append(((p * p + q * r) % MOD, (p * q + q * s) % MOD,
                       (r * p + s * r) % MOD, (r * q + s * s) % MOD))

    a, b = 1, 0  # f(0) = 1
    now = 0
    for x in A + [S]:
        steps = x - now - 1  # 間の普通の場所の数
        k = 0
        while steps > 0:
            if steps & 1:
                p, q, r, s = powers[k]
                a, b = (p * a + q * b) % MOD, (r * a + s * b) % MOD
            steps >>= 1
            k += 1
        if x == S:
            print(a)  # f(S)
        else:
            a, b = b, a  # 禁止の場所
            now = x


main()
