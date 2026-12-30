# ABC422 F - Eat and Ride

[問題ページ](https://atcoder.jp/contests/abc422/tasks/abc422_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りの辺の数を決めておく**

## 問題の要約

頂点 v に着くたびに体重が W_v 増え、辺を通るたびに、その時の体重の分だけ燃料を使います。頂点 1 から各頂点 i までの、燃料の最小を求めてください。

- N, M ≤ 5000

## 考え方

体重は通った頂点によって違うので、そのままでは状態が多すぎます。

見方を変えて、**頂点 v の W_v が、合計に何回足されるか**を考えます。v に着いた後に通る辺の数だけ足されます。だから、「あと何本の辺を通るか」を先に決めておけば、着いたときに `W_v × （残りの辺の数）` を足すだけです。

`dp[k][v]` = 今 v にいて、残り k 本の辺を通ると決めているときの、今までの燃料（後で増える分も先に足したもの）の最小

```
dp[k][v] = min_{隣 u} dp[k + 1][u] + W_v × k
```

出発は、どの k でもよいので `dp[k][1] = W_1 × k` です。頂点 i の答えは `dp[0][i]` です。

同じ頂点を2回通る必要はないので、k は N − 1 以下です。`N × 2M` = 5000万回なので、numpy で、段階ごとにまとめて計算します。

## 小さい例で確認

入力
```text
4 4
1 2 3 4
1 2
1 3
2 3
3 4
```

出力
```text
0
1
1
5
```

4 へは 1 → 3 → 4 で、1 + (1 + 3) = 5 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
W = data[2:2 + N]
U, V = data[2 + N::2] - 1, data[3 + N::2] - 1
ok = U != V
U, V = U[ok], V[ok]
start, goal = np.concatenate((U, V)), np.concatenate((V, U))
order = np.argsort(goal, kind="stable")  # 行き先ごとにまとめる
start, goal = start[order], goal[order]
INF = 1 << 60
if N == 1:
    print(0)
else:
    first = np.flatnonzero(np.concatenate(([True], goal[1:] != goal[:-1])))
    dp = np.full(N, INF, dtype=np.int64)
    dp[0] = W[0] * (N - 1)
    for k in range(N - 2, -1, -1):
        dp = np.minimum.reduceat(dp[start], first) + W * k
        dp[0] = min(int(dp[0]), int(W[0]) * k)
        dp = np.minimum(dp, INF)
    print("\n".join(map(str, dp.tolist())))
```

計算量：O(NM)

## 間違えやすいところ

- 頂点 1 の体重も、着いたときに増えます。

## 覚えておきたいこと

「今までの合計を、毎回足す」費用は、**1つ1つが何回足されるか**に直す。残りの回数を状態にする。
