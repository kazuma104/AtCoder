# ABC384 G - Abs Sum

[問題ページ](https://atcoder.jp/contests/abc384/tasks/abc384_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きいかたまりに分けて、はしだけ別に計算**

## 問題の要約

数列 A, B（長さ N）があります。K 個の質問 (X, Y) に対して、`Σ_{i ≤ X} Σ_{j ≤ Y} |A_i − B_j|` を求めてください。

- N ≤ 10^5、K ≤ 10^4

## 考え方

### 並んでいれば速い

2つの並べ替えた列 a, b について、`Σ|a_i − b_j|` は、「b_j より小さい a の個数と合計」が分かれば、列の長さに比例した時間で計算できます。

### 1000 個ずつのかたまり

A と B を、1000 個ずつのかたまりに分けます。質問 (X, Y) の長方形を3つに分けます。

1. A の、かたまりにぴったり入る部分 × B の 1〜Y
2. A の残り（1000 個未満） × B の、かたまりにぴったり入る部分
3. A の残り × B の残り（どちらも 1000 個未満）

1 は、A のかたまり1つにつき、全部の B_j との差の合計を求めて累積和を取り、足し込んでいけば、Y ごとの答えがすぐに分かります。かたまりは 100 個なので、`100 × 10^5` です。

2 も、A と B を入れかえて同じです。3 は、質問ごとに直接計算します（あらかじめかたまりの中を並べ替えておき、必要な番号のものだけを抜き出します）。

## 小さい例で確認

入力
```text
2
2 4
3 2
4
1 1
1 2
2 1
2 2
```

出力
```text
1
1
2
4
```

|2−3| = 1、|2−2| = 0、|4−3| = 1、|4−2| = 2 です。

## コード

```python
import sys
import numpy as np

SIZE = 1000


def cost(a, b):  # 並べ替えた a について、b のそれぞれとの差の合計
    total = np.zeros(len(a) + 1, dtype=np.int64)
    np.cumsum(a, out=total[1:])
    p = np.searchsorted(a, b)  # b より小さい a の個数
    return b * (2 * p - len(a)) + total[-1] - 2 * total[p]


def whole(A, B):  # かたまりの個数 c ごとの、A の先頭 c 個のかたまりと、B の先頭 j 個の合計
    order = np.argsort(B)
    B_sorted = B[order]
    one = np.zeros(len(B), dtype=np.int64)
    prefix = np.zeros(len(B) + 1, dtype=np.int64)
    for c in range(len(A) // SIZE + 1):
        yield c, prefix
        block = np.sort(A[c * SIZE:(c + 1) * SIZE])
        if len(block) < SIZE:
            break
        one[order] = cost(block, B_sorted)
        prefix[1:] += np.cumsum(one)


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
A, B = data[1:N + 1], data[N + 1:2 * N + 1]
K = int(data[2 * N + 1])
X, Y = data[2 * N + 2::2], data[2 * N + 3::2]
ans = np.zeros(K, dtype=np.int64)
for c, prefix in whole(A, B):
    q = np.flatnonzero(X // SIZE == c)
    ans[q] += prefix[Y[q]]
for c, prefix in whole(B, A):
    q = np.flatnonzero(Y // SIZE == c)
    ans[q] += prefix[X[q]] - prefix[X[q] // SIZE * SIZE]


def sort_blocks(A):  # かたまりごとに、(大きさの順に並べた番号, 値)
    result = []
    for s in range(0, N + 1, SIZE):
        order = np.argsort(A[s:s + SIZE])
        result.append((order, A[s:s + SIZE][order]))
    return result


sorted_a, sorted_b = sort_blocks(A), sort_blocks(B)
for q, (x, y) in enumerate(zip(X.tolist(), Y.tolist())):
    order, value = sorted_a[x // SIZE]
    a = value[order < x % SIZE]
    order, value = sorted_b[y // SIZE]
    b = value[order < y % SIZE]
    ans[q] += cost(a, b).sum()
print("\n".join(map(str, ans.tolist())))
```

計算量：O(N² / 1000 + 1000 K)

## 間違えやすいところ

- 質問ごとに全部を計算し直すと、`10^4 × 10^5` 回以上になります。

## 覚えておきたいこと

先頭からの長方形の質問は、**かたまりに分けて、ぴったりの部分は先に、はしは質問ごとに**。
