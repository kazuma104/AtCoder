# ABC256 G - Black and White Stones

[問題ページ](https://atcoder.jp/contests/abc256/tasks/abc256_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点の色で2×2の行列**

## 問題の要約

正 N 角形（1辺の長さ D）の周りに、距離1ごとに黒か白の石を置きます。どの辺にも、白い石が同じ個数になる置き方は何通りですか（998244353 で割った余り）。

- N ≤ 10^12、D ≤ 10^4

## 考え方

1辺の白い石の数を w と決めて、w = 0〜D+1 の全部で足します。

### 1つの w について

辺の両端の頂点の色を a, b（白なら 1、黒なら 0）とすると、間の D−1 個のうち `w − a − b` 個が白なので、`C(D−1, w−a−b)` 通りです。

これを 2×2 の行列 M の (a, b) の値とします。N 本の辺をぐるっと1周つなげると、置き方の数は **M の N 乗の、左上と右下の合計**になります（最初の頂点と最後の頂点が同じ色）。

行列の累乗は、2乗を繰り返して計算します。N は 10^12 なので40回ほどです。w は1万通りあるので、numpy で全部の w をまとめて計算します。

## 小さい例で確認

入力
```text
3 2
```

出力
```text
10
```

1辺に3個の石があり、全部の辺で白の数がそろう置き方です。

## コード

```python
import numpy as np

N, D = map(int, input().split())
MOD = 998244353
c = [1]  # C(D-1, k)
for k in range(D - 1):
    c.append(c[-1] * (D - 1 - k) % MOD * pow(k + 1, MOD - 2, MOD) % MOD)
# w - a - b を 0 〜 D+1 で考えるため、前後に 0 を付ける
line = np.array([0, 0] + c + [0, 0], dtype=np.int64)
p = line[2:]  # C(D-1, w)（a = b = 0）
q = line[1:-1]  # C(D-1, w-1)（どちらか片方が白）
r = line[:-2]  # C(D-1, w-2)（a = b = 1）


def multiply(x, y):  # 左右対称な 2×2 行列 (p q / q r) の掛け算
    p1, q1, r1 = x
    p2, q2, r2 = y
    cross = q1 * q2 % MOD
    return ((p1 * p2 + cross) % MOD, (p1 * q2 + q1 * r2) % MOD, (cross + r1 * r2) % MOD)


one = np.ones_like(p)
result = (one, 0 * one, one)
power = (p, q, r)
while N > 0:
    if N & 1:
        result = multiply(result, power)
    power = multiply(power, power)
    N >>= 1
print(int((result[0] + result[2]).sum() % MOD))
```

計算量：O(D log N)

## 間違えやすいところ

- 頂点の石は、2本の辺の両方に入ります。

## 覚えておきたいこと

輪のようにつながる数え上げは、**行列の累乗の対角の合計**。
