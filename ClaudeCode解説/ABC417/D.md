# ABC417 D - Takahashi's Expectation

[問題ページ](https://atcoder.jp/contests/abc417/tasks/abc417_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さいテンションの答えを、後ろから表にする**

## 問題の要約

N 個のプレゼントを順にもらいます。価値 P がテンション以上ならテンションが A 上がり、小さければ B 下がります（0 より小さくはならない）。最初のテンション X について、最後のテンションを Q 回答えてください。

- N ≤ 10000、P, A, B ≤ 500、Q ≤ 5×10^5、X ≤ 10^9

## 考え方

### テンションは 1000 以下に落ち着く

テンションが 500 より大きいと、必ず下がります。500 以下のときは、上がっても 1000 以下です。だから、一度 1000 以下になったら、ずっと 1000 以下です。

### 表を後ろから作る

`f[i][t]` = i 番目のプレゼントをもらう前にテンションが t のときの、最後のテンション（t ≤ 1000）。1つ先の表から、

```
f[i][t] = f[i+1][ t + A ]             （t ≤ P）
f[i][t] = f[i+1][ max(0, t − B) ]     （t > P）
```

と求まります。`10000 × 1001` = 1000万個なので、numpy で行ごとに計算します。

### 1000 より大きい X

1000 以下になるまでは、必ず B ずつ下がります。B の累積和を使い、「何個もらったら 1000 以下になるか」を**二分探索**で探し、そこから表を見ます。

## 小さい例で確認

入力
```text
4
3 1 4
1 5 9
2 6 5
3 5 8
3
0
10
1000000000
```

出力
```text
6
0
999999974
```

0 → 1 → 6（1 ≥ 1 で +5）→ 1 → 6 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
P, A, B = data[1:1 + 3 * N].reshape(N, 3).T
X = data[2 + 3 * N:]
TOP = 1000
t = np.arange(TOP + 1)
f = np.zeros((N + 1, TOP + 1), dtype=np.int32)
f[N] = t
for i in range(N - 1, -1, -1):
    p, a, b = int(P[i]), int(A[i]), int(B[i])
    f[i, :p + 1] = f[i + 1, a:a + p + 1]
    f[i, p + 1:] = f[i + 1, np.maximum(0, t[p + 1:] - b)]
down = np.concatenate((np.zeros(1, dtype=np.int64), np.cumsum(B)))
k = np.searchsorted(down, X - TOP)  # X - down[k] <= 1000 となる最初の k
late = k > N  # 最後まで 1000 より大きい
k = np.minimum(k, N)
rest = X - down[k]
ans = np.where(late, rest, f[k, np.minimum(rest, TOP)])
print("\n".join(map(str, ans.tolist())))
```

計算量：O(1000 N + Q log N)

## 間違えやすいところ

- 1000 より大きい間は、P とくらべなくても必ず下がります。

## 覚えておきたいこと

値がすぐに小さい範囲に落ち着くなら、**その範囲だけの表**を作り、大きい間は累積和で飛ばす。
