# ABC391 F - K-th Largest Triplet

[問題ページ](https://atcoder.jp/contests/abc391/tasks/abc391_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい候補から順に、K 個取り出す**

## 問題の要約

数列 A, B, C（長さ N）があります。`A_i B_j + B_j C_k + C_k A_i` の N³ 通りの値のうち、大きい方から K 番目を求めてください。

- N ≤ 2×10^5、K ≤ 5×10^5

## 考え方

A, B, C を大きい順に並べます。すると、番号 (i, j, k) のどれかを増やすと、値は小さくなる（か同じ）です。

一番大きいのは (0, 0, 0) です。**優先度付きキュー**に候補を入れておき、

1. 一番大きいものを取り出す
2. その次の候補を入れる

を K 回行います。

次の候補を、(i+1, j, k), (i, j+1, k), (i, j, k+1) の3つとすると、同じものが何回も入ります。そこで、**どの組も1つの道だけで作られる**ようにします。

- いつも (i, j, k+1) を入れる
- k = 0 のときだけ、(i, j+1, 0) も入れる
- j = k = 0 のときだけ、(i+1, 0, 0) も入れる

これで、(i, j, k) は必ず「i を増やす → j を増やす → k を増やす」の順で作られます。

## 小さい例で確認

入力
```text
2 5
1 2
3 4
5 6
```

出力
```text
31
```

値は大きい順に 44, 38, 34, 34, 31, … です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    A = sorted(data[2:2 + N], reverse=True)
    B = sorted(data[2 + N:2 + 2 * N], reverse=True)
    C = sorted(data[2 + 2 * N:], reverse=True)

    def item(i, j, k):
        a, b, c = A[i], B[j], C[k]
        return (-(a * b + b * c + c * a), i, j, k)

    heap = [item(0, 0, 0)]
    for _ in range(K):
        value, i, j, k = heappop(heap)
        if k + 1 < N:
            heappush(heap, item(i, j, k + 1))
        if k == 0:
            if j + 1 < N:
                heappush(heap, item(i, j + 1, 0))
            if j == 0 and i + 1 < N:
                heappush(heap, item(i + 1, 0, 0))
    print(-value)


main()
```

計算量：O(N log N + K log K)

## 間違えやすいところ

- 同じ組を2回数えると、K 番目がずれます。

## 覚えておきたいこと

「大きい方から K 番目」は、**優先度付きキュー**で順に取り出す。同じものが入らない順番を決める。
