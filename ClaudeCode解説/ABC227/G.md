# ABC227 G - Divisors of Binomial Coefficient

[問題ページ](https://atcoder.jp/contests/abc227/tasks/abc227_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素因数の指数を引き算で**

## 問題の要約

二項係数 C(N, K) の正の約数の個数を求めてください（998244353 で割った余り）。

- N ≤ 10^12、K ≤ 10^6

## 考え方

約数の個数は、素因数分解したときの「指数 + 1」を全部掛けたものです。

```
C(N, K) = N × (N−1) × ... × (N−K+1) ÷ K!
```

### 10^6 以下の素数

N! の中に素数 p がいくつあるかは、`N÷p + N÷p² + ...`（切り捨て）で求められます。C(N, K) の p の指数は、

```
(N! の分) − (K! の分) − ((N−K)! の分)
```

です。

### 10^6 より大きい素数

N−K+1 〜 N の K 個の数を、10^6 以下の素数で割れるだけ割ります（区間ふるい）。10^12 以下の数なので、残りは 1 か、**10^6 より大きい素数1つ**です。

このような素数は、K 個の範囲（10^6 以下）に2回は出てこないので、指数は 1 です。だから、1 でない残りの個数だけ、2 を掛けます。

## 小さい例で確認

入力
```text
10 3
```

出力
```text
16
```

C(10,3) = 120 = 2³×3×5 で、4×2×2 = 16 です。

## コード

```python
import numpy as np

N, K = map(int, input().split())
MOD = 998244353
LIMIT = 10**6 + 1
is_prime = np.ones(LIMIT + 1, dtype=bool)
is_prime[:2] = False
for i in range(2, int(LIMIT**0.5) + 1):
    if is_prime[i]:
        is_prime[i * i::i] = False
primes = np.flatnonzero(is_prime).tolist()


def exponent(n, p):  # n! の中の p の個数
    total = 0
    while n:
        n //= p
        total += n
    return total


first = N - K + 1
rest = np.arange(first, N + 1, dtype=np.int64)  # N-K+1 〜 N
ans = 1
for p in primes:
    if p > N:
        break
    e = exponent(N, p) - exponent(K, p) - exponent(N - K, p)
    ans = ans * (e + 1) % MOD
    q = p
    while q <= N:  # q = p, p^2, ... の倍数を p で割る
        start = -first % q
        if start >= K:
            break
        rest[start::q] //= p
        q *= p
large = int((rest > 1).sum())
print(ans * pow(2, large, MOD) % MOD)
```

計算量：O(K log log K + 素数の数 × log N)

## 間違えやすいところ

- K = 0 のときは C(N, 0) = 1 で、約数は1個です。

## 覚えておきたいこと

階乗の素因数の個数は **N÷p + N÷p² + …**。大きい素数は、割った残りで数える。
