# ABC255 D - ±1 Operation 2

[問題ページ](https://atcoder.jp/contests/abc255/tasks/abc255_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えて累積和**

## 問題の要約

数列 A の全部の数を X にするために必要な ±1 の回数（`Σ|A_i − X|`）を、Q 個の X について答えてください。

- N, Q ≤ 2×10^5

## 考え方

A を小さい順に並べ、累積和を作っておきます。

X より小さいものが k 個あるとすると（二分探索で求める）、

- 小さい k 個：`X × k − (k 個の合計)`
- 残りの N−k 個：`(残りの合計) − X × (N − k)`

の合計が答えです。

## 小さい例で確認

入力
```text
3 2
1 4 6
3
10
```

出力
```text
6
19
```

|1−3| + |4−3| + |6−3| = 2 + 1 + 3 = 6 です。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

N, Q = map(int, input().split())
A = sorted(map(int, input().split()))
total = [0]
for a in A:
    total.append(total[-1] + a)
for _ in range(Q):
    x = int(input())
    k = bisect_left(A, x)
    low = x * k - total[k]
    high = (total[N] - total[k]) - x * (N - k)
    print(low + high)
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 質問のたびに全部足すと、最大で400億回になります。

## 覚えておきたいこと

`Σ|A_i − X|` は、**並べ替え + 累積和 + 二分探索**。
