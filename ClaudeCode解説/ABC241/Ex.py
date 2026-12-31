def main():
    N, M = map(int, input().split())
    MOD = 998244353
    A = []
    B = []
    for _ in range(N):
        a, b = map(int, input().split())
        A.append(a)
        B.append(b + 1)

    # 分子の展開：集合ごとの次数と係数
    degree = [0]
    coef = [1]
    for a, b in zip(A, B):
        p = -pow(a, b, MOD)
        degree += [d + b for d in degree]
        coef += [c * p % MOD for c in coef]

    ans = 0
    for i in range(N):
        c = pow(A[i], M, MOD)
        for j in range(N):
            if j != i:
                c = c * A[i] % MOD * pow(A[i] - A[j], -1, MOD) % MOD
        value = [c]  # c × A_i^(M - 次数)
        for b in B:
            p = pow(A[i], -b, MOD)
            value += [v * p % MOD for v in value]
        for d, x, v in zip(degree, coef, value):
            if d <= M:
                ans += x * v
        ans %= MOD
    print(ans)


main()
