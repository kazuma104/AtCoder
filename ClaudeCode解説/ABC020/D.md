# ABC020 D - LCM Rush

[問題ページ](https://atcoder.jp/contests/abc020/tasks/abc020_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：約数と包除原理**

## 問題の要約

1 から N までの整数 i について、LCM(i, K) の合計を 10^9+7 で割った余りを求めてください。

- N, K ≤ 10^9

## 考え方

### 最大公約数で分ける

`LCM(i, K) = i × K ÷ GCD(i, K)` です。GCD の値 d は K の約数なので、約数ごとに分けて考えます。10^9 以下の数の約数は最大でも 1344 個です。

GCD(i, K) = d のとき、i = d × j と書けます。すると、

```
LCM(i, K) = K × j      （j は K÷d と互いに素、j ≤ N÷d）
```

答えは `K × (そのような j の合計)` を、すべての d で足したものです。

### 互いに素な数の合計

K÷d の素因数が p, q なら、「p の倍数でも q の倍数でもない数」の合計が必要です。**包除原理**を使います。

```
全体 − (p の倍数) − (q の倍数) + (pq の倍数)
```

m の倍数の合計は `m × (1 + 2 + ... + n÷m)` で一発です。素因数は最大9種類なので、組み合わせは多くても 2^9 = 512 通りです。

## 小さい例で確認

入力
```text
4 6
```

出力
```text
30
```

LCM は i = 1, 2, 3, 4 の順に 6, 6, 6, 12 で、合計は 30 です。

## コード

```python
N, K = map(int, input().split())
MOD = 10**9 + 7

# K の素因数
primes = []
x = K
p = 2
while p * p <= x:
    if x % p == 0:
        primes.append(p)
        while x % p == 0:
            x //= p
    p += 1
if x > 1:
    primes.append(x)

# K の約数
divisors = []
p = 1
while p * p <= K:
    if K % p == 0:
        divisors.append(p)
        if p * p != K:
            divisors.append(K // p)
    p += 1


def coprime_sum(n, m):
    # 1~n のうち、m と互いに素な数の合計
    terms = [1]  # 包除原理で使う数。符号つき
    for q in primes:
        if m % q == 0:
            terms += [-t * q for t in terms]
    total = 0
    for t in terms:
        c = n // abs(t)
        total += t * c * (c + 1) // 2
    return total


ans = 0
for d in divisors:
    ans += coprime_sum(N // d, K // d)
print(ans * K % MOD)
```

計算量：O(√K + 約数の個数 × 2^素因数の種類数)

## 間違えやすいところ

- `i ÷ GCD` の範囲は N ではなく `N ÷ d` までです。
- 互いに素かどうかを調べる相手は K ではなく `K ÷ d` です。

## 覚えておきたいこと

LCM や GCD の合計は、**GCD の値ごとに分けて**考える。
