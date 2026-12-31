# ABC315 F - Shortcuts

[問題ページ](https://atcoder.jp/contests/abc315/tasks/abc315_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：飛ばすのは30個まで**

## 問題の要約

チェックポイント 1, 2, …, N を順に通ります。1 と N 以外は飛ばせますが、C 個飛ばすと `2^(C−1)` の罰則が付きます。`移動距離 + 罰則` の最小値を求めてください。

- N ≤ 10^4、座標は 0〜10^4

## 考え方

1つも飛ばさなければ、距離は多くても `10^4 × 1.42×10^4` = 約1.4億です。`2^28` は約2.7億なので、**30個以上飛ばすのは必ず損**です。

`dp[c][i]` = 「今までに c 個飛ばして、チェックポイント i にいるとき」の最小の距離とします。直前に k 個続けて飛ばしたとすると、

```
dp[c][i] = min_k ( dp[c − k][i − 1 − k] + （i−1−k から i への距離） )
```

c が30通り、k が30通り以下なので、約450万回です。

### numpy でまとめる

k ≥ 1 の部分は、小さい c の表だけを使うので、全部の i をまとめて計算できます。

k = 0 の部分は、同じ c の1つ前を使います。「飛ばさないときの、最初からの距離」`D[i]` を引いておくと、`dp[c][i] − D[i]` は、前からの**最小値の累積**になるので、これもまとめて計算できます。

## 小さい例で確認

入力
```text
6
0 0
1 1
2 0
0 1
1 0
2 1
```

出力
```text
5.828427124746190
```

いくつか飛ばして、距離と罰則の合計を最小にします。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=float)
N = int(data[0])
X, Y = data[1::2], data[2::2]
LIMIT = min(30, N - 1)
# dist[k][i] = i - 1 - k から i への距離
dist = [None] * LIMIT
for k in range(LIMIT):
    dist[k] = np.hypot(X[k + 1:] - X[:-k - 1], Y[k + 1:] - Y[:-k - 1])
D = np.concatenate([[0], np.cumsum(dist[0])])
dp = []
ans = float("inf")
for c in range(LIMIT):
    best = np.full(N, np.inf)
    if c == 0:
        best[0] = 0
    for k in range(1, c + 1):
        best[k + 1:] = np.minimum(best[k + 1:], dp[c - k][:-k - 1] + dist[k])
    best = np.minimum.accumulate(best - D) + D
    dp.append(best)
    ans = min(ans, best[-1] + (2 ** (c - 1) if c > 0 else 0))
print(f"{ans:.15f}")
```

計算量：O(N × 30²)

## 間違えやすいところ

- 0個のときの罰則は 0 で、1個のときは 1 です。

## 覚えておきたいこと

罰則が2倍ずつ増えるなら、**使う回数は log 程度**しかない。
