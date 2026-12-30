# ABC381 G - Fibonacci Product

[問題ページ](https://atcoder.jp/contests/abc381/tasks/abc381_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：フィボナッチ型の数列の積を、√ずつに分けて計算**

## 問題の要約

`a_1 = x, a_2 = y, a_n = a_{n−1} + a_{n−2}` のとき、`a_1 × … × a_N` を 998244353 で割った余りを求めてください（テストケースは5個以下）。

- N ≤ 10^18

## 考え方

### 一般項

`φ = (1 + √5)/2`、`ψ = (1 − √5)/2` とすると、`a_n = α φ^n + β ψ^n` です。mod 998244353 では √5 にあたる整数がないので、`a + b√5` という形の数（整数2つの組）で計算します。

`q = φ/ψ` とすると、

```
a_1 … a_N = Π β ψ^i ( 1 + (α/β) q^i )
```

で、`Π_{i} (1 + c q^i)` が計算できればよいです。

### N を小さくする

p = 998244353 とすると、この世界では `φ^{p+1} = ψ^{p+1} = −1` です。だから、`a_{n+p+1} = −a_n` となり、p + 1 個ごとに符号が変わるだけでくり返します。1周期の積は、`q^i` が輪をつくることを使って、式で求まります。残りは p + 1 個より少ないです。

### √ずつに分ける

`m ≒ √N` とし、`g(z) = Π_{i<m} (1 + z q^i)` という多項式を考えます。`g(c), g(c q^m), g(c q^{2m}), …` の m 個を掛ければ、m² 個分の積になります。

- g の係数は、**q 二項定理**という公式で、すぐに分かります
- 等比数列の m 個の点での値は、**1回の畳み込み**（FFT）で全部求まります（`jk = C(j+k, 2) − C(j, 2) − C(k, 2)` を使う、**チャープ Z 変換**）

m は約3万2千なので、FFT は軽いです。m² 個に足りない残りは、1つずつ掛けます。

## 小さい例で確認

入力
```text
1
4 1 1
```

出力
```text
6
```

1 × 1 × 2 × 3 = 6 です。

## コード

```python
import sys
import numpy as np

MOD = 998244353
# 組 (a, b) は a + b √5 を表す


def mul(x, y):
    a, b = x
    c, d = y
    return (a * c + 5 * b * d) % MOD, (a * d + b * c) % MOD


def power(x, n):
    result = (1, 0)
    while n:
        if n & 1:
            result = mul(result, x)
        x = mul(x, x)
        n >>= 1
    return result


def inverse(x):
    a, b = x
    n = pow(a * a - 5 * b * b, -1, MOD)
    return a * n % MOD, -b * n % MOD


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


half = pow(2, -1, MOD)
PHI = (half, half)
PSI = (half, MOD - half)
Q = mul(PHI, inverse(PSI))


def order():  # Q が 1 にもどるまでの回数（p + 1 の約数）
    n = MOD + 1
    x, p = n, 2
    while x > 1:
        if p * p > x:
            p = x
        if x % p == 0:
            while x % p == 0:
                x //= p
            while n % p == 0 and power(Q, n // p) == (1, 0):
                n //= p
        p += 1
    return n


ORDER = order()
LIMIT = 31600
# q^i を先に作る
powers = [(1, 0)]
for _ in range(2 * LIMIT + 5):
    powers.append(mul(powers[-1], Q))


def triangle(base, n):  # base^{C(i, 2)} を i = 0 〜 n-1
    result = [(1, 0)]
    step = (1, 0)
    for _ in range(n - 1):
        result.append(mul(result[-1], step))
        step = mul(step, base)
    return result


def q_product(c, n):  # Π_{i<n} (1 + c q^i)
    m = int(n**0.5)
    while m * m > n:
        m -= 1
    result = (1, 0)
    if m > 0:
        # [m]! / [k]! [m-k]! の計算（1 - q^i の積）
        fact = [(1, 0)]
        for i in range(1, m + 1):
            a, b = powers[i]
            fact.append(mul(fact[-1], ((1 - a) % MOD, -b % MOD)))
        inv = [None] * (m + 1)
        inv[m] = inverse(fact[m])
        for i in range(m, 0, -1):
            a, b = powers[i]
            inv[i - 1] = mul(inv[i], ((1 - a) % MOD, -b % MOD))
        # 係数は q^{C(k,2)} × 二項係数 × c^k。値を求める点は (q^m)^j
        w = powers[m]
        tri_q = triangle(Q, m + 1)
        tri_w = triangle(w, 2 * m + 1)
        tri_inv = triangle(inverse(w), m + 1)
        F = []
        ck = fact[m]
        for k in range(m + 1):
            x = mul(mul(inv[k], inv[m - k]), mul(tri_q[k], ck))
            F.append(mul(x, tri_inv[k]))
            ck = mul(ck, c)
        F.reverse()
        fa, fb = np.array(F, dtype=np.int64).T
        ga, gb = np.array(tri_w, dtype=np.int64).T
        aa, bb = convolve(fa, ga), convolve(fb, gb)
        ab = convolve((fa + fb) % MOD, (ga + gb) % MOD)
        A = ((aa + 5 * bb) % MOD)[m:2 * m].tolist()
        B = ((ab - aa - bb) % MOD)[m:2 * m].tolist()
        for j in range(m):
            result = mul(result, mul((A[j], B[j]), tri_inv[j]))
    z = mul(c, power(Q, m * m))
    for _ in range(n - m * m):
        result = mul(result, ((1 + z[0]) % MOD, z[1]))
        z = mul(z, Q)
    return result


def solve(N, x, y):
    if x == 0 and y == 0:
        return 0
    # a_0 = y - x、a_1 = x から α, β を求める（a_n = α φ^n + β ψ^n）
    a0 = (y - x) % MOD
    d = inverse((0, 1))  # 1 / (φ - ψ) = 1 / √5
    t = mul((a0, 0), PSI)
    alpha = mul(((x - t[0]) % MOD, -t[1] % MOD), d)
    beta = ((a0 - alpha[0]) % MOD, -alpha[1] % MOD)
    c = mul(mul(alpha, inverse(beta)), Q)  # i = 1 から始める
    times, n = divmod(N, MOD + 1)
    if times > 0:
        # 1 周期分：Π_{i < ORDER} (1 + c q^i) = 1 - (-c)^ORDER
        z = power((-c[0] % MOD, -c[1] % MOD), ORDER)
        whole = power(((1 - z[0]) % MOD, -z[1] % MOD), (MOD + 1) // ORDER)
        L = MOD + 1
        whole = mul(whole, mul(power(beta, L), power(PSI, L * (L + 1) // 2)))
        result = power(whole, times)
        if times % 2 == 1 and n % 2 == 1:
            result = (-result[0] % MOD, -result[1] % MOD)
    else:
        result = (1, 0)
    part = mul(q_product(c, n), mul(power(beta, n), power(PSI, n * (n + 1) // 2)))
    return mul(result, part)[0]


data = list(map(int, sys.stdin.read().split()))
for i in range(1, len(data), 3):
    print(solve(*data[i:i + 3]))
```

計算量：O(√p log p)（p = 998244353）

## 間違えやすいところ

- √5 にあたる整数はないので、`a + b√5` の組で計算します。答えの b は必ず 0 になります。

## 覚えておきたいこと

等比数列のような項の長い積は、**√ずつの多項式に分けて、等比数列の点でまとめて値を求める**。
