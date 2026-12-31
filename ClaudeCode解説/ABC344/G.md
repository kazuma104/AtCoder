# ABC344 G - Points and Comparison

[問題ページ](https://atcoder.jp/contests/abc344/tasks/abc344_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：かたまりの中で、あいまいな所だけ直接調べる**

## 問題の要約

N 個の点と、Q 本の直線 `y = A x + B` があります（A と B は、決まった式で作られる乱数）。直線ごとに、「直線の上か、それより上にある点の個数」を求め、その合計を答えてください。

- N ≤ 5000、Q ≤ 10^7

## 考え方

条件は、点 (X, Y) について `B ≤ Y − A X` です。全部の組を調べると 500億回になります。

### A の近い直線をかたまりにする

直線を A の小さい順に並べ、約3000本ずつの**かたまり**に分けます。1つのかたまりの中では、A は `A_最小 〜 A_最大` の狭い範囲にあります。

点 (X, Y) を1つ決めると、`Y − A X` の値は、かたまりの中では、両端の A で計算した2つの値 low と high の間にあります。だから、

- `B ≤ low` の直線：必ず条件に合う
- `B > high` の直線：必ず合わない
- `low < B ≤ high` の直線：直接調べる

となります。かたまりの中を **B の小さい順**に並べておけば、1つ目の個数と、3つ目の範囲は、二分探索ですぐに分かります。

### 調べる個数

A も B もばらばらの乱数なので、かたまりが K 個なら、点1つについて直接調べる直線は、全部のかたまりを合わせても約 `Q ÷ K` 本の数倍です。K を約3000にすると、全体で数千万回になり、numpy なら計算できます。

### 乱数

`G_n = 48271^n × G_0` を `2^31 − 1` で割った余りなので、「前半に 48271^k を掛けると後半になる」ことを使って、長さを2倍ずつに伸ばして作ります。

## 小さい例で確認

入力
```text
2
1 3
0 5
10
1 5 20
```

出力
```text
13
```

公式の例と同じです。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    X = np.array(data[1:1 + 2 * N:2], dtype=np.int64)
    Y = np.array(data[2:2 + 2 * N:2], dtype=np.int64)
    Q, G0, Ra, Rb = data[1 + 2 * N:]
    MOD = 2**31 - 1

    def generate(first):  # first から始めて、3 つおきの乱数を Q 個作る
        G = np.empty(Q, dtype=np.int64)
        G[0] = G0 * pow(48271, first, MOD) % MOD
        n = 1
        while n < Q:
            m = min(n, Q - n)
            G[n:n + m] = G[:m] * pow(48271, 3 * n, MOD) % MOD
            n += m
        return G

    A = generate(1) % (2 * Ra + 1) - Ra
    B = (generate(2) * MOD + generate(3)) % (2 * Rb + 1) - Rb
    order = np.argsort(A)
    A, B = A[order], B[order]
    size = max(1, int(Q**0.5))
    ans = 0
    for s in range(0, Q, size):
        a, b = A[s:s + size], B[s:s + size]
        p, q = Y - a[0] * X, Y - a[-1] * X
        order = np.argsort(b)
        a, b = a[order], b[order]
        l = np.searchsorted(b, np.minimum(p, q), side="right")
        r = np.searchsorted(b, np.maximum(p, q), side="right")
        ans += int(l.sum())
        # 点ごとに、l 番目から r - 1 番目の直線を直接調べる
        width = r - l
        point = np.repeat(np.arange(N), width)
        start = np.cumsum(width) - width
        line = np.arange(len(point)) - start[point] + l[point]
        ans += int(np.count_nonzero(b[line] <= Y[point] - a[line] * X[point]))
    print(ans)


main()
```

計算量：およそ O(Q log Q + √Q × N log Q)（A と B が乱数のとき）

## 間違えやすいところ

- 直線の上にちょうどある点も数えます。

## 覚えておきたいこと

量が多いときは、**似たものをかたまりにして、確実な分はまとめて数え、あいまいな分だけ直接調べる**。
