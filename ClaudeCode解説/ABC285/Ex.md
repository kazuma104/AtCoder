# ABC285 Ex - Avoid Square Number

[問題ページ](https://atcoder.jp/contests/abc285/tasks/abc285_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平方数になる場所を決めて、引いたり足したりする**

## 問題の要約

長さ N の正の整数の列で、全部の積が `Π p_i^{E_i}`（p_i は i 番目の素数）で、どの数も平方数でないものは何通りですか（10^9 + 7 で割った余り）。

- N, K, E_i ≤ 10000

## 考え方

### 包除原理

「平方数の場所」を j 個決めて、残りは自由とした数え方を `G(j)` とすると、

```
答え = Σ_j (−1)^j × C(N, j) × G(j)
```

です。

### G(j) を求める

素数ごとに、「指数 E を N 個の場所に分ける方法」を別々に考えて掛ければよいです。決めた j 個の場所では、指数は**偶数**でなければなりません。

これは、多項式で表すと、

```
1/(1 − x²)^j × 1/(1 − x)^(N−j)   の x^E の係数
```

です。

### j を1つ増やす

`1/(1 − x²) = 1/(1 − x) × 1/(1 + x)` なので、j を1つ増やすことは、多項式を `(1 + x)` で割ることと同じです。割った後の係数は、

```
新[e] = 元[e] − 元[e−1] + 元[e−2] − …
```

で、符号を付けた累積和で求まります。長さは1万なので、1回が O(10000)、これを N 回行います。

それぞれの j で、K 個の素数の係数を全部掛けて `G(j)` とします。掛け算も、numpy で「半分ずつ組にして掛ける」と速いです。

## 小さい例で確認

入力
```text
2 2
2 1
```

出力
```text
2
```

積が 12 になるのは (1,12), (2,6), (3,4), (4,3), (6,2), (12,1) で、1 も 4 も含まないのは (2,6), (6,2) の2通りです。

## コード

```python
import numpy as np

MOD = 10**9 + 7
N, K = map(int, input().split())
E = np.array(input().split(), dtype=np.int64)
top = int(E.max())

# j = 0 のとき: C(e + N - 1, e)
inv = [0, 1]
for i in range(2, max(top, N) + 1):
    inv.append(MOD - MOD // i * inv[MOD % i] % MOD)
coefficient = [1]
for e in range(1, top + 1):
    coefficient.append(coefficient[-1] * (N + e - 1) % MOD * inv[e] % MOD)
g = np.array(coefficient, dtype=np.int64)
sign = np.where(np.arange(top + 1) % 2 == 0, 1, -1)

ans = 0
choose = 1  # (-1)^j C(N, j)
for j in range(N + 1):
    product = g[E]
    while len(product) > 1:  # 半分ずつ組にして掛ける
        half = len(product) // 2
        rest = product[2 * half:]
        product = product[:half] * product[half:2 * half] % MOD
        if len(rest):
            product[0] = product[0] * rest[0] % MOD
    ans += choose * int(product[0])
    if j < N:
        choose = -choose * (N - j) % MOD * inv[j + 1] % MOD
        g = np.cumsum(g * sign) % MOD * sign % MOD  # (1 + x) で割る
print(ans % MOD)
```

計算量：O(N(K + max E))

## 間違えやすいところ

- 1 も平方数です（指数が全部 0）。

## 覚えておきたいこと

「どれも〜でない」は**包除原理**。1つ増やす変化が「多項式を1つ割る」だけなら、累積和で済む。
