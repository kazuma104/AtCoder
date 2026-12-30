# ABC291 F - Teleporter and Closed off

[問題ページ](https://atcoder.jp/contests/abc291/tasks/abc291_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：都市 k を飛びこえる移動を1回選ぶ**

## 問題の要約

N 個の都市があり、都市 i からは、番号が 1〜M 大きい都市のうち決まったものへ移動できます。k = 2〜N−1 のそれぞれについて、都市 k を通らずに 1 から N へ行く最小の移動回数を求めてください（無理なら −1）。

- N ≤ 10^5、M ≤ 10

## 考え方

移動はいつも番号の大きい方へ進みます。だから、都市 k を通らない行き方には、「k より小さい都市 i から、k より大きい都市 j へ**飛びこえる**移動」がちょうど1回あります。

先に、次の2つを求めておきます。

- `start[i]` = 都市 1 から i までの最小回数
- `goal[j]` = 都市 j から N までの最小回数

すると、k の答えは、k を飛びこえる移動 i → j の全部についての、

```
start[i] + 1 + goal[j]
```

の最小値です（i へ行くまでに k は通らず、j の後も k は通らない）。

飛びこえる移動は、`i = k − 1, …, k − M + 1` と、`j ≤ i + M` だけなので、1つの k につき `M²/2` = 約50個です。numpy で、「移動の長さ」と「i と k の差」ごとにまとめて計算します。

## 小さい例で確認

入力
```text
5 2
11
01
11
10
00
```

出力
```text
2 3 2
```

k = 2 は 1→3→5、k = 3 は 1→2→4→5 です。

## コード

```python
import sys
import numpy as np

data = sys.stdin.read().split()
N, M = int(data[0]), int(data[1])
S = data[2:]
INF = 10**9
start = [INF] * (N + M + 1)
start[0] = 0
for i in range(N):
    d = start[i] + 1
    for j, c in enumerate(S[i], 1):
        if c == "1" and d < start[i + j]:
            start[i + j] = d
goal = [INF] * (N + M + 1)
goal[N - 1] = 0
for i in range(N - 2, -1, -1):
    goal[i] = min((goal[i + j] for j, c in enumerate(S[i], 1) if c == "1"), default=INF) + 1

start = np.array(start[:N])
goal = np.array(goal)
can = np.frombuffer("".join(S).encode(), dtype=np.uint8).reshape(N, M) == ord("1")
ans = np.full(N + M + 1, INF)
for length in range(2, M + 1):  # i から i + length への移動
    cost = np.where(can[:, length - 1], start + 1 + goal[length:N + length], INF)
    for d in range(1, length):  # 都市 i + d を飛びこえる
        ans[d:N + d] = np.minimum(ans[d:N + d], cost)
ans[ans >= INF] = -1
print(*ans[1:N - 1].tolist())
```

計算量：O(NM²)

## 間違えやすいところ

- k ごとに最初から計算し直すと `N²M` で間に合いません。

## 覚えておきたいこと

「1か所を通らない」問題は、**そこを飛びこえる1回**に注目し、前と後ろの結果をつなぐ。
