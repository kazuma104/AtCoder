# ABC330 G - Inversion Squared

[問題ページ](https://atcoder.jp/contests/abc330/tasks/abc330_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：転倒数を3つに分けて、期待値で計算する**

## 問題の要約

1〜N の順列 P のうち、いくつかの場所の値が決まっています（−1 は自由）。条件に合う全部の順列について、転倒数の**2乗**の合計を求めてください（998244353 で割った余り）。

- N ≤ 3000

## 考え方

自由な場所が m 個、自由な値も m 個あります。自由な値を場所にランダムに入れると考えて、期待値を求め、最後に `m!` を掛けます。

### 3つに分ける

転倒数 = X + S + Y とします。

- X：決まった場所同士（定数）
- S：自由な場所と決まった場所の間。i 番目の自由な場所に、v 番目の自由な値を入れたときの個数を `c[i][v]` とすると、`S = Σ_i c[i][σ(i)]`
- Y：自由な場所同士

`E[(X + S + Y)²] = X² + E[S²] + E[Y²] + 2X E[S] + 2X E[Y] + 2 E[S Y]` を計算します。

### それぞれの期待値

- `E[S]` = （c の全部の合計）÷ m
- `E[S²]`：同じ場所の分は `Σ c² ÷ m`。違う2か所の分は、行も列も違う2マスの積の合計を `m(m−1)` で割ったもの。`（全体）² − Σ（行の合計）² − Σ（列の合計）² + Σ c²` で求まる
- `E[Y] = m(m−1)/4`、`E[Y²] = E[Y]² + m(m−1)(2m+5)/72`（よく知られた分散の式）
- `E[S Y]`：場所 i に値 v を入れたときの Y の期待値は、
  - i が関係する分：`( i × (m−1−v) + (m−1−i) × v ) ÷ (m−1)`
  - 残り：`(m−1)(m−2)/4`

  なので、`c[i][v]` を掛けて全部足し、m で割る

c は、「場所と値」の表の2次元の累積和で O(N²) で求まります。

## 小さい例で確認

入力
```text
3
3 -1 -1
```

出力
```text
13
```

(3,1,2) は 2² = 4、(3,2,1) は 3² = 9 です。

## コード

```python
import sys
import numpy as np

MOD = 998244353
N = int(sys.stdin.readline())
A = list(map(int, sys.stdin.readline().split()))
used = [False] * (N + 1)
for a in A:
    if a > 0:
        used[a] = True
values = np.array([v for v in range(1, N + 1) if not used[v]], dtype=np.int64)
m = len(values)

# 場所を左から進めながら、left[v] = 左にある決まった値で v より大きいものの個数、
# right[v] = 右にある決まった値で v より小さいものの個数
left = np.zeros(m, dtype=np.int64)
right = np.zeros(m, dtype=np.int64)
fixed = np.array([v for v in range(1, N + 1) if used[v]], dtype=np.int64)
if m:
    right = np.searchsorted(fixed, values).astype(np.int64)
total = squares = rows = weighted = 0
cols = np.zeros(m, dtype=np.int64)
v = np.arange(m, dtype=np.int64)
X = 0
seen = np.zeros(N + 2, dtype=np.int64)  # 決まった場所同士の転倒数用
i = 0
for a in A:
    if a > 0:
        X += int(seen[a + 1:].sum())
        seen[a] = 1
        k = int(np.searchsorted(values, a))
        left[:k] += 1  # a より小さい値
        right[k:] -= 1  # a より大きい値
    else:
        c = left + right
        s = int(c.sum())
        total += s
        rows += s * s
        squares += int((c * c).sum())
        cols += c
        weighted += int((c * (i * (m - 1 - v) + (m - 1 - i) * v)).sum())
        i += 1


def inv(x):
    return pow(x % MOD, MOD - 2, MOD)


pairs = total * total - rows - sum(x * x for x in cols.tolist()) + squares
ES = total * inv(m)
ES2 = squares * inv(m) + pairs * inv(m * (m - 1))
EY = m * (m - 1) * inv(4)
EY2 = EY * EY + m * (m - 1) * (2 * m + 5) * inv(72)
ESY = (weighted * inv(m - 1) + total * (m - 1) * (m - 2) * inv(4)) * inv(m)
ans = X * X + ES2 + EY2 + 2 * X * ES + 2 * X * EY + 2 * ESY
for k in range(1, m + 1):
    ans = ans * k % MOD
print(ans % MOD)
```

計算量：O(N²)

## 間違えやすいところ

- m = 0 や m = 1 のとき、0 で割る項は、分子も 0 なので 0 とします。

## 覚えておきたいこと

2乗の合計は、**項に分けて、期待値を1つずつ**計算する。
