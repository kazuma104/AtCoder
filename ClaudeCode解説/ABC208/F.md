# ABC208 F - Cumulative Sum

[問題ページ](https://atcoder.jp/contests/abc208/tasks/abc208_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：多項式なら少しの値で決まる**

## 問題の要約

`f(n, 0) = n^K`、`f(n, m) = f(n−1, m) + f(n, m−1)`、`f(0, m) = 0` とします。f(N, M) を 10^9+7 で割った余りを求めてください。

- N ≤ 10^18、M ≤ 30、K ≤ 2.5×10^6

## 考え方

### f は多項式

`f(n, m)` は、`f(1, m−1) + ... + f(n, m−1)`、つまり**累積和**です。

`n^K` は n の K 次の多項式です。多項式の累積和をとると、次数が1つ増えた多項式になります。だから、`f(n, M)` は n の **K + M 次の多項式**です。

D 次の多項式は、**D + 1 個の点での値**が分かれば、どこでの値も計算できます（ラグランジュ補間）。

### 手順

1. n = 0, 1, ..., D（D = K + M）について `n^K` を計算する
2. 累積和を M 回とって、`f(0, M), ..., f(D, M)` を求める
3. ラグランジュ補間で `f(N, M)` を求める

点が 0, 1, 2, ... のときのラグランジュ補間は、次の式です。

```
f(N) = Σ f(i) × (N−i 以外の (N−j) の積) ÷ (i! × (D−i)! × (−1)^(D−i))
```

「i 以外の積」は、前からの累積の積と、後ろからの累積の積を掛けて求めます。

点は約250万個あるので、全部を numpy でまとめて計算します。累積の積は、正方形の表に並べて、縦横に掛けていくことで速く計算します。

## 小さい例で確認

入力
```text
3 1 2
```

出力
```text
14
```

1 + 4 + 9 = 14 です。

## コード

```python
import numpy as np

N, M, K = map(int, input().split())
MOD = 10**9 + 7


def cumulative_product(a):
    # 累積の積。正方形に並べて、横→縦の順に掛ける
    size = int(len(a)**0.5) + 1
    b = np.ones(size * size, dtype=np.int64)
    b[:len(a)] = a
    b = b.reshape(size, size)
    for i in range(1, size):
        b[:, i] = b[:, i] * b[:, i - 1] % MOD
    for i in range(1, size):
        b[i] = b[i] * b[i - 1, -1] % MOD
    return b.reshape(-1)[:len(a)]


D = K + M
n = np.arange(D + 1, dtype=np.int64)

# n^K（繰り返し2乗法）
f = np.ones(D + 1, dtype=np.int64)
base = n.copy()
k = K
while k > 0:
    if k % 2 == 1:
        f = f * base % MOD
    base = base * base % MOD
    k //= 2
for _ in range(M):  # 累積和を M 回
    f = np.cumsum(f) % MOD

if N <= D:
    print(int(f[N]))
else:
    # 階乗の逆数
    top = int(cumulative_product(np.maximum(n, 1))[-1])
    down = n[::-1].copy()  # D, D-1, ..., 0
    down[-1] = 1
    first = np.concatenate([[pow(top, MOD - 2, MOD)], down[:-1]])
    inverse = cumulative_product(first)[::-1]  # inverse[i] = 1 / i!

    x = (N % MOD - n) % MOD
    before = np.concatenate([[1], cumulative_product(x)[:-1]])  # i より前の積
    after = np.concatenate([[1], cumulative_product(x[::-1])[:-1]])[::-1]  # i より後の積
    terms = f * before % MOD * after % MOD * inverse % MOD * inverse[::-1] % MOD
    sign = np.where((D - n) % 2 == 0, 1, -1)
    print(int((terms * sign).sum() % MOD))
```

計算量：O((K + M) × M)

## 間違えやすいところ

- N は 10^18 まであるので、累積和を N まで計算することはできません。

## 覚えておきたいこと

**多項式の累積和は多項式**。次数 + 1 個の値から、遠くの値も分かる。
