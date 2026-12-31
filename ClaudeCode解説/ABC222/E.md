# ABC222 E - Red and Blue Tree

[問題ページ](https://atcoder.jp/contests/abc222/tasks/abc222_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：通る回数を数えて部分和**

## 問題の要約

木の上で、駒を A_1 → A_2 → … → A_M と最短で動かします。辺を赤か青に塗り、「赤を通った回数 − 青を通った回数」が K になる塗り方は何通りですか（998244353 で割った余り）。

- N ≤ 1000、M ≤ 100

## 考え方

### 辺ごとの通る回数

道は決まっているので、それぞれの辺を**通る回数** c が先に計算できます。頂点を根から調べておき、2頂点から上にたどって、辺の回数を数えます。

### 部分和の問題

赤の合計を R、青の合計を B とすると、

```
R + B = 全部の合計 S、R − B = K  →  R = (S + K) ÷ 2
```

だから、「辺からいくつか選んで、通る回数の合計を R にする方法の数」という**部分和**の問題になります。S は最大で約10万です。

S + K が奇数やマイナスなら 0 通りです。通る回数が 0 の辺は、どちらの色でもよいので、DP の中で自然に2倍になります。

## 小さい例で確認

入力
```text
3 2 0
1 3
1 2
2 3
```

出力
```text
2
```

2本の辺を1回ずつ通るので、片方を赤、片方を青にする2通りです。

## コード

```python
import numpy as np

N, M, K = map(int, input().split())
A = list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

parent = [0] * (N + 1)
depth = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            depth[to] = depth[v] + 1
            order.append(to)

count = [0] * (N + 1)  # 頂点 v と親の間の辺を通る回数
for a, b in zip(A, A[1:]):
    while a != b:  # 深い方を上へ
        if depth[a] < depth[b]:
            a, b = b, a
        count[a] += 1
        a = parent[a]

S = sum(count)
if (S + K) % 2 == 1 or not 0 <= S + K <= 2 * S:
    print(0)
else:
    R = (S + K) // 2
    dp = np.zeros(R + 1, dtype=np.int64)
    dp[0] = 1
    for v in range(2, N + 1):
        c = count[v]
        if c <= R:
            new = dp.copy()
            new[c:] += dp[:R + 1 - c]
            dp = new % 998244353
    print(int(dp[R]))
```

計算量：O(NM + N × S)

## 間違えやすいところ

- 1回も通らない辺も、2通りの塗り方があります。

## 覚えておきたいこと

「差が K」は、合計と合わせて**片方の合計が決まる**。部分和の問題になる。
