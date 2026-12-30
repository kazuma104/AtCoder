# ABC279 Ex - Sum of Prod of Min

[問題ページ](https://atcoder.jp/contests/abc279/tasks/abc279_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：五角数定理で、ほとんどの項が消える**

## 問題の要約

合計が M になる正の整数の列 S_1, …, S_N の全部について、`Π min(k, S_k)` を合計し、素数 200003 で割った余りを求めてください。

- N ≤ 10^12、N ≤ M ≤ 2N

## 考え方

### 多項式で表す

`min(k, 1) x + min(k, 2) x² + min(k, 3) x³ + …` を計算すると、

```
x (1 − x^k) ÷ (1 − x)²
```

になります。これを k = 1〜N で全部掛けた式の、x^M の係数が答えです。`m = M − N` とすると、

```
[x^m]  Π_{k=1}^{N} (1 − x^k) ÷ (1 − x)^(2N)
```

### 五角数定理

m ≤ N なので、k は無限まで掛けても係数は変わりません。すると、有名な**オイラーの五角数定理**が使えます。

```
Π (1 − x^k) = 1 − x − x² + x⁵ + x⁷ − x¹² − x¹⁵ + …
```

0 でない項は、指数が `j(3j − 1)/2`（j = 0, ±1, ±2, …）のものだけで、符号は `(−1)^j` です。m ≤ 10^12 までで約160万個です。

### 係数を足す

`1 ÷ (1 − x)^(2N)` の x^t の係数は `C(t + 2N − 1, t)` です。数が大きいので、素数 p = 200003 に対する**リュカの定理**（p 進法の桁ごとの二項係数の積）を使います。桁は3つほどで、numpy でまとめて計算できます。

## 小さい例で確認

入力
```text
2 3
```

出力
```text
3
```

(1,2) は 1×2 = 2、(2,1) は 1×1 = 1 です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
P = 200003
fact = [1] * P
for i in range(1, P):
    fact[i] = fact[i - 1] * i % P
inv = [1] * P
inv[P - 1] = pow(fact[P - 1], P - 2, P)
for i in range(P - 1, 0, -1):
    inv[i - 1] = inv[i] * i % P
fact = np.array(fact, dtype=np.int64)
inv = np.array(inv, dtype=np.int64)


def comb(n, r):  # リュカの定理。n と r は配列
    result = np.ones(len(n), dtype=np.int64)
    while n.any():
        a, b = n % P, r % P
        c = fact[a] * inv[b] % P * inv[a - b] % P
        result = result * np.where(a >= b, c, 0) % P
        n, r = n // P, r // P
    return result


m = M - N
limit = int((2 * m / 3) ** 0.5) + 3
j = np.arange(-limit, limit + 1, dtype=np.int64)
t = m - j * (3 * j - 1) // 2
ok = t >= 0
j, t = j[ok], t[ok]
value = comb(t + 2 * N - 1, t)
print(int(np.where(j % 2 == 0, value, -value).sum() % P))
```

計算量：O(√M)

## 間違えやすいところ

- 桁の二項係数で、下の方が大きいときは 0 です。

## 覚えておきたいこと

「足して M になる列の、積の合計」は**多項式の積の係数**。`Π(1 − x^k)` を見たら五角数定理。
