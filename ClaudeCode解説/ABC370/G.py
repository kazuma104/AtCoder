import sys


def main():
    N, M = map(int, input().split())
    MOD = 998244353
    root = int(N**0.5)
    while root * root > N:
        root -= 1
    while (root + 1) ** 2 <= N:
        root += 1
    # small[x] は x 以下、large[i] は N // i 以下
    # s = 3 で割った余りが 1 と 2 の素数の個数の合計、t = 個数の差（余り1 − 余り2）
    s_small = [0] * (root + 1)
    t_small = [0] * (root + 1)
    s_large = [0] * (root + 1)
    t_large = [0] * (root + 1)
    for x in range(1, root + 1):
        a, b = (x + 2) // 3 - 1, (x + 1) // 3  # 1 は除く
        s_small[x], t_small[x] = a + b, a - b
        y = N // x
        a, b = (y + 2) // 3 - 1, (y + 1) // 3
        s_large[x], t_large[x] = a + b, a - b
    primes = []
    for p in range(2, root + 1):
        if p == 3:
            primes.append(3)
            continue
        if p % 3 == 0 or s_small[p] == s_small[p - 1]:
            continue
        primes.append(p)
        sign = 1 if p % 3 == 1 else -1
        s0, t0 = s_small[p - 1], t_small[p - 1]
        q = p * p
        top = min(root, N // q)
        for i in range(1, top + 1):
            j = i * p
            if j <= root:
                s, t = s_large[j], t_large[j]
            else:
                j = N // j
                s, t = s_small[j], t_small[j]
            s_large[i] -= s - s0
            t_large[i] -= sign * (t - t0)
        for x in range(root, q - 1, -1):
            j = x // p
            s_small[x] -= s_small[j] - s0
            t_small[x] -= sign * (t_small[j] - t0)
    # choose[e] = C(e + M - 1, e)
    choose = [1]
    for e in range(1, 40):
        choose.append(choose[-1] * (e + M - 1) % MOD * pow(e, -1, MOD) % MOD)
    ok = [[True] * 40, [(e + 1) % 3 != 0 for e in range(40)], [e % 2 == 0 for e in range(40)]]
    count = len(primes)

    def prime_sums(x):  # x 以下の素数の個数と、余りが 1 か 3 の素数の個数
        i = 0
        if x <= root:
            s, t = s_small[x], t_small[x]
        else:
            i = N // x
            s, t = s_large[i], t_large[i]
        three = 1 if x >= 3 else 0
        return s + three, (s + t) // 2 + three

    total = 1  # n = 1
    bad = 1

    def dfs(n, k, f, g):
        # n に、primes[k] 以上の素数を掛けたものを全部加える。f = d(n)、g = 割れないときだけの d(n)
        nonlocal total, bad
        rest = N // n
        # 1 個だけ掛けて終わり
        a, b = prime_sums(rest)
        if k > 0:
            c, d = below[k]
            a -= c
            b -= d
        if a > 0:
            total += f * M % MOD * a
            bad += g * M % MOD * b
        for i in range(k, count):
            p = primes[i]
            if p * p > rest:
                break
            kind = ok[p % 3]
            m = n * p
            e = 1
            while m * p <= N:
                # p を e 個使って、さらに大きい素数へ
                f1 = f * choose[e] % MOD
                g1 = g * choose[e] % MOD if kind[e] else 0
                if N // m > p:
                    dfs(m, i + 1, f1, g1)
                m *= p
                e += 1
                # p を e 個（2 個以上）で終わり
                total += f * choose[e] % MOD
                if kind[e]:
                    bad += g * choose[e] % MOD

    below = [(0, 0)]  # primes[k] より小さい素数の個数
    for p in primes:
        c, d = below[-1]
        below.append((c + 1, d + (p % 3 != 2)))
    dfs(1, 0, 1, 1)
    print((total - bad) % MOD)


main()
