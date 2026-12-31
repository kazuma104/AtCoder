# ABC211 D - Number of Shortest paths

[問題ページ](https://atcoder.jp/contests/abc211/tasks/abc211_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：BFSで道の数も数える**

## 問題の要約

N 個の都市と M 本の道路があり、どの道路も1時間かかります。都市 1 から N への最短の経路は何通りありますか（mod 10^9+7）。

- N, M ≤ 2×10^5

## 考え方

**幅優先探索（BFS）**で、都市 1 からの距離を求めながら、「最短で着く方法の数」も一緒に数えます。

都市 v から隣の都市 to を見たとき、

- 初めて見る → 距離は v の距離 + 1。方法の数は v と同じ
- すでに見たが、距離がちょうど v の距離 + 1 → 別の最短経路なので、v の方法の数を**足す**

BFS では、v を調べるときには、v の方法の数はもう決まっています。

## 小さい例で確認

入力
```text
4 4
1 2
1 3
2 4
3 4
```

出力
```text
2
```

1→2→4 と 1→3→4 の2通りです。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

MOD = 10**9 + 7
dist = [-1] * (N + 1)
ways = [0] * (N + 1)
dist[1] = 0
ways[1] = 1
queue = [1]
for v in queue:
    for to in graph[v]:
        if dist[to] < 0:
            dist[to] = dist[v] + 1
            queue.append(to)
        if dist[to] == dist[v] + 1:
            ways[to] = (ways[to] + ways[v]) % MOD
print(ways[N])
```

計算量：O(N + M)

## 間違えやすいところ

- 着けないときは、方法の数が 0 のままなので、そのまま 0 を出力できます。

## 覚えておきたいこと

最短経路の数は、**距離がちょうど1増える道だけ**を足す。
