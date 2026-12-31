# ABC485 G - Similar Adjacent Subarrays

[問題ページ](https://atcoder.jp/contests/abc485/tasks/abc485_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：短い幅は直接、長い幅は目印の場所で調べる**

## 問題の要約

数列 A の、となり合う同じ長さの 2 つの部分 `A_{a+1..b}` と `A_{b+1..c}`（b − a = c − b）で、対応する要素が**ちょうど 1 か所だけ違う**ものの個数を求めてください。

- N ≤ 2×10^5

## 考え方

長さ d を決めると、`e_i = （A_i ≠ A_{i+d} なら 1）` という列の、長さ d の窓の合計がちょうど 1 のものを数える問題です。

### 短い d（500 以下）

numpy の累積和で、窓の合計を全部計算します。1 つの d で O(N) です。

### 長い d

場所 0, d, 2d, … に**目印**を置くと、長さ d の窓には、必ず目印が 1 つだけ入ります。目印の個数は、全部の d で合わせても、`N/d` の合計なので 100 万くらいです。

目印 p ごとに、違う場所（e = 1）を、右側に近い順に f1, f2、左側に近い順に g1, g2 と求めます。窓がちょうど 1 つの違う場所を含むのは、

- f1 を含み、f2 と g1 を含まない
- g1 を含み、g2 と f1 を含まない

のどちらかで、窓の始まりの範囲から、個数がすぐに計算できます。

### 次の違う場所を求める

「A の i からと j からが、何文字同じか」が分かればよいです。長さ 2^k の部分ごとの**ハッシュ**の表を作っておき、大きい k から順に、同じなら 2^k 進む、とします（ダブリング）。numpy で、全部の目印をまとめて計算します。左向きは、A を逆にした列で同じことをします。

ハッシュは乱数で作るので、間違える確率はとても小さいです。

## 小さい例で確認

入力
```text
5
1 2 1 3 1
```

出力
```text
6
```

長さ 1 の組は、4 つとも違います。長さ 2 では (1,2)(1,3) と (2,1)(3,1) が、1 か所ずつ違います。

## コード

```python
import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    A = np.unique(data[1:], return_inverse=True)[1].astype(np.int32)
    ans = 0
    LIMIT = min(500, N // 2)
    c = np.zeros(N + 1, dtype=np.int32)
    for d in range(1, LIMIT + 1):
        n = N - d
        np.cumsum(A[d:] != A[:n], out=c[1:n + 1])
        ans += int(np.count_nonzero(c[d:n + 1] - c[:n + 1 - d] == 1))
    if N // 2 <= LIMIT:
        print(ans)
        return

    rng = np.random.default_rng()
    value = rng.integers(0, 1 << 63, N, dtype=np.uint64)  # 値ごとの乱数
    K = N.bit_length()
    factors = rng.integers(0, 1 << 62, K, dtype=np.uint64) * np.uint64(2) + np.uint64(1)

    def build(x):  # tables[k][i] = i から 2^k 個のハッシュ（はみ出すなら乱数）
        tables = []
        h = value[x]
        for k in range(K):
            full = rng.integers(0, 1 << 63, N + 3, dtype=np.uint64)
            full[:len(h)] = h
            tables.append(full)
            w = 1 << k
            if len(h) <= w:
                break
            h = (h[:-w] ^ (h[:-w] >> np.uint64(29))) * factors[k] + h[w:]
        return tables

    def same(tables, i, j):  # i からと j からが、何個同じか
        result = np.empty(len(i), dtype=np.int64)
        for s in range(0, len(i), 1 << 14):  # 少しずつ計算すると、メモリの出し入れが速い
            x, y = i[s:s + (1 << 14)].copy(), j[s:s + (1 << 14)].copy()
            for k in range(len(tables) - 1, -1, -1):
                step = (tables[k][x] == tables[k][y]).astype(np.int64) << k
                x += step
                y += step
            result[s:s + (1 << 14)] = x - i[s:s + (1 << 14)]
        return result

    ds = np.arange(LIMIT + 1, N // 2 + 1)
    times = (N - ds - 1) // ds + 1  # 目印の個数
    d = np.repeat(ds, times)
    first = np.repeat(np.cumsum(times) - times, times)
    p = (np.arange(len(d)) - first) * d
    right = build(A)
    left = build(A[::-1])
    f1 = p + same(right, p, p + d)
    f2 = np.minimum(f1 + 1, N - d)
    f2 = f2 + same(right, f2, f2 + d)
    # 逆にした列では、場所 i は N - 1 - i
    i = N - p - d
    g1 = p - 1 - same(left, i, i + d)
    i = np.minimum(N - g1 - d, N - d)
    g2 = N - 1 - (i + same(left, i, i + d)) - d
    g2 = np.where(g1 < 0, -1, g2)
    low = np.maximum(np.maximum(g1 + 1, p - d + 1), f1 - d + 1)
    high = np.minimum(p, f2 - d)
    ans += int(np.maximum(high - low + 1, 0).sum())
    low = np.maximum(g2 + 1, p - d + 1)
    high = np.minimum(g1, f1 - d)
    ans += int(np.maximum(high - low + 1, 0).sum())
    print(ans)


main()
```

計算量：O(N × 500 + N log² N)

## 間違えやすいところ

- 長い d でも窓を全部調べると、O(N²) になります。

## 覚えておきたいこと

「長さ d の窓」は、**d ごとの目印を必ず 1 つ含む**。目印の合計は `N log N` 個くらい（調和級数）。
