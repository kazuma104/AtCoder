# ABC257 F - Teleporter Setting

[問題ページ](https://atcoder.jp/contests/abc257/tasks/abc257_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行き先未定の町を0番とする**

## 問題の要約

N 個の町と M 個のテレポーターがあります。一部のテレポーターは片方の行き先が決まっていません。全部の未定の行き先を町 i にしたときの、町 1 から町 N への最短時間を、i = 1〜N について答えてください。

- N, M ≤ 3×10^5

## 考え方

未定の行き先を**町 0** と考えて、町 0 も入れたグラフを作ります。「未定を町 i にする」とは、「町 0 と町 i を同じ町にする」ことです。

町 1 からの距離 `a[v]` と、町 N からの距離 `b[v]` を、**幅優先探索（BFS）**で求めておきます。町 i と 0 を同じにしたときの最短は、次の中の最小です。

- 0 と i のつながりを使わない：`a[N]`
- 1 → … → i、0 → … → N：`a[i] + b[0]`
- 1 → … → 0、i → … → N：`a[0] + b[i]`

i ごとに O(1) で求まります。

## 小さい例で確認

入力
```text
3 2
0 1
0 3
```

出力
```text
1 2 1
```

i=2 なら 1 → 2 → 3 で2分です。i=1 なら 1-3 が直接つながるので1分です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
INF = 10**9


def bfs(start):
    dist = [INF] * (N + 1)
    dist[start] = 0
    queue = [start]
    for v in queue:
        for to in graph[v]:
            if dist[to] == INF:
                dist[to] = dist[v] + 1
                queue.append(to)
    return dist


a = bfs(1)
b = bfs(N)
ans = []
for i in range(1, N + 1):
    d = min(a[N], a[i] + b[0], a[0] + b[i])
    ans.append(d if d < INF else -1)
print(*ans)
```

計算量：O(N + M)

## 間違えやすいところ

- i ごとに BFS をやり直すと、間に合いません。

## 覚えておきたいこと

「まだ決まっていない相手」は、**仮の頂点**を1つ作って考える。
