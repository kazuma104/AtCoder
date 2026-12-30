# ABC264 F - Monochromatic Path

[問題ページ](https://atcoder.jp/contests/abc264/tasks/abc264_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列を反転したかを状態にする**

## 問題の要約

白黒のマスがあり、行 i の反転は R_i 円、列 j の反転は C_j 円です。(1,1) から右と下だけで (H,W) まで、全部同じ色の道ができるようにする最小の費用を求めてください。

- H, W ≤ 2000

## 考え方

マス (i, j) にいるとき、関係するのは「行 i を反転したか r」と「列 j を反転したか c」だけです。

目標の色 t（0 か 1）を決めておくと、今のマスの色が t になるには `A ^ r ^ c = t` でなければなりません（^ は XOR）。だから、**r を決めれば c も決まり**ます。状態は「目標の色 t と r」の4通りです。

`dp[t][r]` = マス (i, j) に着く最小の費用、とします。

- 左から来る：行は同じなので r は同じ。新しい列の c が 1 なら C_j を払う
- 上から来る：列は同じなので c は同じ。上のマスの r' は `A(上) ^ c ^ t`。新しい行の r が 1 なら R_i を払う

### 速くする

マスは400万個あるので、**斜めの線**（i + j が同じマス）ごとに numpy でまとめて計算します。斜めの線の上のマスは、1つ前の線だけから決まります。

## 小さい例で確認

入力
```text
2 2
3 4
1 9
01
10
```

出力
```text
4
```

行1（3円）と列1（1円）を反転すると、全部白になります。

## コード

```python
import sys
import numpy as np

data = sys.stdin.buffer.read().split()
H, W = int(data[0]), int(data[1])
R = np.array(data[2:2 + H], dtype=np.int64)
C = np.array(data[2 + H:2 + H + W], dtype=np.int64)
A = np.frombuffer(b"".join(data[2 + H + W:]), dtype=np.uint8).astype(np.int64) - 48
INF = 10**18

# dp[t][r][i+1] = 今の斜めの線の、行 i のマスの最小の費用（前後に余分を付ける）
dp = np.full((2, 2, H + 2), INF, dtype=np.int64)
for t in range(2):
    for r in range(2):
        c = int(A[0]) ^ r ^ t
        dp[t, r, 1] = r * R[0] + c * C[0]
old = A[:1]  # 1 つ前の線の色（行 low_old から）
low_old = 0
for s in range(1, H + W - 1):
    low, high = max(0, s - W + 1), min(H - 1, s)  # この線の行の範囲
    rows = np.arange(low, high + 1)
    color = A[rows * W + s - rows]
    # 上のマス (i-1, j) の色
    up = np.zeros(high - low + 1, dtype=np.int64)
    up_rows = rows - 1
    inside = (up_rows >= low_old) & (up_rows < low_old + len(old))
    up[inside] = old[up_rows[inside] - low_old]
    new = np.full_like(dp, INF)
    for t in range(2):
        for r in range(2):
            c = color ^ r ^ t
            from_left = dp[t, r, low + 1:high + 2] + c * C[s - rows]
            before = up ^ c ^ t  # 上のマスの行を反転したか
            above = np.where(before == 0, dp[t, 0, low:high + 1], dp[t, 1, low:high + 1])
            new[t, r, low + 1:high + 2] = np.minimum(from_left, above + r * R[rows])
    dp = np.minimum(new, INF)
    old = color
    low_old = low
print(int(dp[:, :, H].min()))
```

計算量：O(HW)

## 間違えやすいところ

- 同じ行や列を2回反転しても元にもどるだけなので、0回か1回だけ考えます。

## 覚えておきたいこと

行や列の反転の問題は、**今いる行と列を反転したか**だけを状態に持つ。
