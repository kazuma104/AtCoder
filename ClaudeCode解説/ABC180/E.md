# ABC180 E - Traveling Salesman among Aerial Cities

[問題ページ](https://atcoder.jp/contests/abc180/tasks/abc180_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：巡回セールスマン問題**

## 問題の要約

N 個の都市を全部まわって、都市 1 に戻る最小のコストを求めてください。コストは `|p−a| + |q−b| + max(0, r−c)` です。

- N ≤ 17

## 考え方

全部の順番を試すと `16!` 通りになってしまいます。

「**どの都市を訪れたか**」と「**今いる都市**」が同じなら、訪れた順番は関係なく、コストの小さいものだけ残せば十分です。

`dp[訪れた都市の集合][今いる都市]` = 最小のコスト

状態は `2^17 × 17` = 約220万個、それぞれから次の都市を17通り試すので、約3800万回の計算になります。

集合は小さい番号から順に決まっていくので、numpy では「訪れた数が同じ集合」をまとめて計算します。

## 小さい例で確認

入力
```text
2
0 0 0
1 2 3
```

出力
```text
9
```

行きは 1+2+3 = 6、帰りは 1+2+0 = 3 です。

## コード

```python
import numpy as np

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
cost = np.array([
    [abs(p - a) + abs(q - b) + max(0, r - c) for p, q, r in P]
    for a, b, c in P
], dtype=np.int64)

INF = 10**15
dp = np.full((1 << N, N), INF, dtype=np.int64)
for v in range(1, N):
    dp[1 << v, v] = cost[0, v]  # 都市 1（番号 0）から出発

masks = np.arange(1 << N)
size = sum((masks >> v) & 1 for v in range(N))  # 訪れた都市の数
for k in range(2, N + 1):
    group = masks[size == k]
    for v in range(N):
        s = group[(group >> v) & 1 == 1]  # v を含む集合
        # v の直前にいた都市を全部くらべる
        dp[s, v] = (dp[s ^ (1 << v)] + cost[:, v]).min(axis=1)
print(int(dp[-1, 0]))
```

計算量：O(2^N × N²)

## 間違えやすいところ

- 行きと帰りでコストが違います（上るときだけコストがかかる）。

## 覚えておきたいこと

順番を決める問題で N ≤ 17 くらいなら、**(訪れた集合, 今の場所)** の DP。
