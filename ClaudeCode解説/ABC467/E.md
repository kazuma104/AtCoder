# ABC467 E - Adjacent Sums (hard)

[問題ページ](https://atcoder.jp/contests/abc467/tasks/abc467_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最初に足す数を x とすると、折れ線の最小になる**

## 問題の要約

0〜M−1 の数列 A と B があります。A_i に 1 を足す操作を何回か行い、どの i でも「`A_i + A_{i+1}` を M で割った余りが B_i」となるようにする、最小の回数を求めてください。

- N ≤ 2×10^5、M ≤ 10^9

## 考え方

A_1 に足す回数を x（0 ≤ x < M）とします。すると、ほかの目標も全部決まります。

- 1, 3, 5, … 番目の目標は、x が増えると 1 ずつ**増える**
- 2, 4, 6, … 番目の目標は、1 ずつ**減る**

x = 0 のときの、必要な回数を e_i とすると、x のときの回数は

- 奇数番目：`(e_i + x) mod M`
- 偶数番目：`(e_i − x) mod M`

### どこで最小になるか

合計は、x について折れ線です。区切れる場所以外では、x が 1 増えると、「奇数番目の個数 − 偶数番目の個数」、つまり 0 か 1 だけ増えます。だから、最小になるのは、**区切りの始まり**だけです。

- x = 0
- 奇数番目が M から 0 にもどる `x = M − e_i`
- 偶数番目が 0 から M − 1 にもどる `x = e_i + 1`

この全部の候補で、合計を計算します。e を並べておけば、「M だけずれる個数」は二分探索で求まります。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3 5
1 2 3
0 4
```

出力
```text
4
```

x = 0 なら目標は 1, 4, 0 で、0 + 2 + 2 = 4 回です。x = 1 なら 2, 3, 1 で 1 + 1 + 3 = 5、x = 3 なら 4, 1, 3 で 3 + 4 + 0 = 7 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
A, B = data[2:2 + N], data[2 + N:]
sign = np.ones(N, dtype=np.int64)
sign[1::2] = -1
# x = 0 のときの目標 c：c_1 = A_1、c_{i+1} = B_i - c_i
goal = sign * np.cumsum(sign * np.concatenate((A[:1], B)))
e = (goal - A) % M
plus, minus = np.sort(e[::2]), np.sort(e[1::2])
X = np.concatenate(([0], M - plus, minus + 1))
X = X[X < M]
cost = int(e.sum()) + X * (len(plus) - len(minus))
cost -= M * (len(plus) - np.searchsorted(plus, M - X, "left"))  # e >= M - x
cost += M * np.searchsorted(minus, X, "left")  # e < x
print(int(cost.min()))
```

計算量：O(N log N)

## 間違えやすいところ

- x を 0〜M−1 の全部で試すと、M が 10^9 なので間に合いません。

## 覚えておきたいこと

1つ決めれば全部決まる問題は、**その値 x の折れ線**にして、折れる場所だけを調べる。
