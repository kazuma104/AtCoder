# ABC437 D - Sum of Differences

[問題ページ](https://atcoder.jp/contests/abc437/tasks/abc437_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べておけば、絶対値が外れる**

## 問題の要約

数列 A と B の全部の組について、`|A_i − B_j|` を足した値を、998244353 で割った余りで求めてください。

- N, M ≤ 3×10^5

## 考え方

B を小さい順に並べ、累積和を作ります。A の1つの数 a について、a 以下の B が k 個で、その合計が s のとき（B 全体の合計は T）、

- a 以下の B：`a − B_j` の合計は `a k − s`
- a より大きい B：`B_j − a` の合計は `(T − s) − a (M − k)`

k は**二分探索**で求まります。a ごとに O(log M) です。

## 小さい例で確認

入力
```text
2 3
3 5
1 4 6
```

出力
```text
12
```

3 からは 2 + 1 + 3 = 6、5 からは 4 + 1 + 1 = 6 で、合計は 12 です。

## コード

```python
from bisect import bisect_right
from itertools import accumulate

N, M = map(int, input().split())
A = list(map(int, input().split()))
B = sorted(map(int, input().split()))
total = [0] + list(accumulate(B))
T = total[M]
ans = 0
for a in A:
    k = bisect_right(B, a)
    s = total[k]
    ans += a * k - s + (T - s) - a * (M - k)
print(ans % 998244353)
```

計算量：O((N + M) log M)

## 間違えやすいところ

- 余りをとってから大小をくらべてはいけません。

## 覚えておきたいこと

絶対値の合計は、**片方を並べて、小さい方と大きい方に分け**、累積和。
