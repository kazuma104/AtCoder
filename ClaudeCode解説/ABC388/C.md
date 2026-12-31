# ABC388 C - Various Kagamimochi

[問題ページ](https://atcoder.jp/contests/abc388/tasks/abc388_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並んでいるので、二分探索**

## 問題の要約

小さい順に並んだ N 個の餅があります。大きさが半分以下の餅を、上に乗せられます。上と下の組は何通りですか。

- N ≤ 5×10^5

## 考え方

下の餅 b を決めると、上に乗せられるのは、大きさが `b ÷ 2` 以下のものです。並んでいるので、その個数は**二分探索**（`bisect`）で分かります。

大きさは整数なので、「2a ≤ b」は「a ≤ b // 2」と同じです。

全部の b について足します。

## 小さい例で確認

入力
```text
6
2 3 4 4 7 10
```

出力
```text
8
```

10 に 4 個、7 に 2 個、4 に 1 個ずつです。

## コード

```python
from bisect import bisect_right

N = int(input())
A = list(map(int, input().split()))
print(sum(bisect_right(A, b // 2) for b in A))
```

計算量：O(N log N)

## 間違えやすいところ

- 大きさが同じでも、別の餅なら別の組と数えます。

## 覚えておきたいこと

並んだ列で「x 以下の個数」は、**二分探索**。
