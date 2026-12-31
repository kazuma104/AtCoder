# ABC331 C - Sum of Numbers Greater Than Me

[問題ページ](https://atcoder.jp/contests/abc331/tasks/abc331_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値ごとの合計を、大きい方から足す**

## 問題の要約

数列 A のそれぞれの要素について、「A_i より大きい要素の合計」を求めてください。

- N ≤ 2×10^5、A_i ≤ 10^6

## 考え方

A を小さい順に並べて、累積和を作ります。A_i より大きい要素は、並べた列の後ろの方に固まっています。

「A_i 以下の要素の個数」を**二分探索**で求めると、k 個なら、

```
答え = （全部の合計） − （小さい方から k 個の合計）
```

です。

## 小さい例で確認

入力
```text
5
1 4 1 4 2
```

出力
```text
10 0 10 0 8
```

1 より大きいのは 4, 4, 2 です。

## コード

```python
from bisect import bisect_right
from itertools import accumulate

N = int(input())
A = list(map(int, input().split()))
B = sorted(A)
total = [0] + list(accumulate(B))
print(*[total[N] - total[bisect_right(B, a)] for a in A])
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ値は「より大きい」に含まれません。`bisect_right` を使います。

## 覚えておきたいこと

「〜より大きいものの合計」は、**並べ替え + 累積和 + 二分探索**。
