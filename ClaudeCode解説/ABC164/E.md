# ABC164 E - Two Currencies

[問題ページ](https://atcoder.jp/contests/abc164/tasks/abc164_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：銀貨の枚数を状態にする**

## 問題の要約

N 個の都市を鉄道で移動します。運賃は銀貨で A 枚、時間は B 分です。都市 i では、D_i 分かけて C_i 枚の銀貨を手に入れられます（何回でも）。最初の銀貨は S 枚です。都市 1 から、ほかの全部の都市への最短の時間を求めてください。

- N ≤ 50、M ≤ 100、A ≤ 50

## 考え方

### 状態を増やす

「どの都市にいるか」だけでなく、「**銀貨を何枚持っているか**」も状態にします。

銀貨は、最大でも 2500 枚あれば十分です。どの都市へも、最大49本の鉄道で行け、1本の運賃は50枚以下だからです。2500 枚より多く持っていても、2500 枚として扱います。

状態は `50 × 2501` = 約12万個です。

### ダイクストラ法

- 鉄道に乗る：銀貨が足りれば、(隣の都市, 銀貨 − A) へ B 分で移る
- 両替する：(同じ都市, 銀貨 + C) へ D 分で移る

都市ごとに、最初に取り出したときの時間が答えです。

## 小さい例で確認

入力
```text
3 2 1
1 2 1 2
1 3 2 4
1 11
1 2
2 5
```

出力
```text
2
14
```

都市2へは2分。そこで3回両替して（6分）、都市1に戻り（2分）、都市3へ（4分）行けば、合計14分です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M, S = map(int, input().split())
graph = [[] for _ in range(N)]
for _ in range(M):
    u, v, a, b = map(int, input().split())
    graph[u - 1].append((v - 1, a, b))
    graph[v - 1].append((u - 1, a, b))
exchange = [tuple(map(int, input().split())) for _ in range(N)]

MAX = 2500
INF = float("inf")
dist = [[INF] * (MAX + 1) for _ in range(N)]
S = min(S, MAX)
dist[0][S] = 0
answer = [None] * N
heap = [(0, 0, S)]  # (時間, 都市, 銀貨)
while heap:
    t, v, s = heappop(heap)
    if dist[v][s] < t:
        continue
    if answer[v] is None:  # 初めて着いた
        answer[v] = t
    c, d = exchange[v]
    ns = min(MAX, s + c)
    if t + d < dist[v][ns]:
        dist[v][ns] = t + d
        heappush(heap, (t + d, v, ns))
    for u, a, b in graph[v]:
        if s >= a and t + b < dist[u][s - a]:
            dist[u][s - a] = t + b
            heappush(heap, (t + b, u, s - a))
print("\n".join(map(str, answer[1:])))
```

計算量：O(状態の数 × log)

## 間違えやすいところ

- 銀貨の枚数に上限を付けないと、状態が限りなく増えてしまいます。

## 覚えておきたいこと

お金や燃料があるときは、**(場所, 持っている量)** を頂点にする。
