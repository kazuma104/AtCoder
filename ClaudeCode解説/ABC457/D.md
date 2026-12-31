# ABC457 D - Raise Minimum

[問題ページ](https://atcoder.jp/contests/abc457/tasks/abc457_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最小値を二分探索で決める**

## 問題の要約

数列 A に、「i を選び、A_i に i を足す」操作を K 回まで行えます。A の最小値の、最大を求めてください。

- N ≤ 2×10^5、A_i, K ≤ 10^18

## 考え方

「最小値を x 以上にできるか」を考えます。A_i が x より小さければ、`⌈(x − A_i) ÷ i⌉` 回必要です。必要な回数の合計が K 以下なら、できます。

x が小さいほど簡単なので、**二分探索**ができます。x の上限は、`A_1 + K` ≤ 2×10^18 です（1番目は 1 ずつしか増えないため）。

numpy でまとめて計算します。合計は 64 ビットをこえることがあるので、先に小数で大まかに計算し、大きすぎるものは、すぐに「できない」とします。

## 小さい例で確認

入力
```text
3 4
1 2 3
```

出力
```text
3
```

4 にするには 3 + 1 + 1 = 5 回かかります。3 なら 2 + 1 + 0 = 3 回です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
A = data[2:]
step = np.arange(1, N + 1)
low, high = int(A.min()), int(A[0]) + K + 1
while high - low > 1:
    x = (low + high) // 2
    times = (np.maximum(x - A, 0) + step - 1) // step
    if times.sum(dtype=np.float64) < 4e18 and int(times.sum()) <= K:
        low = x
    else:
        high = x
print(low)
```

計算量：O(N log K)

## 間違えやすいところ

- 割り算は切り上げです。

## 覚えておきたいこと

「最小値の最大」は、**答えを決めて、必要な回数を数える二分探索**。
