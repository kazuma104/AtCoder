# ABC021 C - 正直者の高橋くん

[問題ページ](https://atcoder.jp/contests/abc021/tasks/abc021_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：BFS で最短経路の数え上げ**

## 問題の要約

N 個の町と M 本の道路があります。町 a から町 b への最短経路は何通りありますか。10^9+7 で割った余りを答えてください。

## 考え方

BFS をしながら、距離と一緒に**経路の数**も覚えます。

- `dist[v]`：a から v への最短距離
- `ways[v]`：その最短距離で着く方法の数

町 v から隣の町 u を見るとき、次のようにします。

1. u が初めてなら、`dist[u] = dist[v] + 1` としてキューに入れる
2. `dist[u] = dist[v] + 1` なら、v を通るのも最短なので、`ways[u] += ways[v]`

BFS は近い順に進むので、v を取り出したとき `ways[v]` はもう完成しています。

## 小さい例で確認

入力
```text
4
1 4
5
1 2
1 3
2 4
3 4
2 3
```

出力
```text
2
```

最短は2本の道路で、1→2→4 と 1→3→4 の2通りです。1→2→3→4 は3本なので数えません。

## コード

```python
from collections import deque

N = int(input())
a, b = map(int, input().split())
M = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    x, y = map(int, input().split())
    graph[x].append(y)
    graph[y].append(x)

MOD = 10**9 + 7
dist = [-1] * (N + 1)
ways = [0] * (N + 1)
dist[a] = 0
ways[a] = 1
queue = deque([a])
while queue:
    v = queue.popleft()
    for u in graph[v]:
        if dist[u] == -1:
            dist[u] = dist[v] + 1
            queue.append(u)
        if dist[u] == dist[v] + 1:
            ways[u] = (ways[u] + ways[v]) % MOD
print(ways[b])
```

計算量：O(N + M)

## 間違えやすいところ

- 2つ目の `if` を `elif` にすると、初めて見つけたときの分を足し忘れます。
- すべての経路を1本ずつ数えると、数が多すぎて終わりません。

## 覚えておきたいこと

最短経路の**本数**は、BFS のついでに足し算で求まる。
