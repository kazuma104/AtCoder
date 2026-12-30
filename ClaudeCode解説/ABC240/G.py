from array import array


def main():
    N, X, Y, Z = map(int, input().split())
    MOD = 998244353
    X, Y, Z = abs(X), abs(Y), abs(Z)
    if X + Y + Z > N or (X + Y + Z - N) % 2:
        print(0)
        return
    fact = array("i", [1]) * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = array("i", [1]) * (N + 1)
    inv[N] = pow(fact[N], MOD - 2, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    ans = 0
    # z 方向に k 回、残りの n = N - k 回は x と y
    for k in range(Z, N - X - Y + 1, 2):
        n = N - k
        up = (k + Z) // 2
        p = (n + X + Y) // 2
        q = (n + X - Y) // 2
        # C(N,k) × C(k,up) × C(n,p) × C(n,q) を、階乗でまとめて書く
        ways = inv[up] * inv[k - up] % MOD * fact[n] % MOD
        ways = ways * inv[p] % MOD * inv[n - p] % MOD
        ways = ways * inv[q] % MOD * inv[n - q] % MOD
        ans += ways
    print(ans % MOD * fact[N] % MOD)


main()
