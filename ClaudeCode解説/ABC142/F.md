# ABC142 F - Pure

[問題ページ](https://atcoder.jp/contests/abc142/tasks/abc142_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最も短い閉路**

## 問題の要約

一方通行のグラフから、頂点をいくつか選びます。選んだ頂点の間の辺を全部残したとき、どの頂点も「入る辺が1本、出る辺が1本」になるものを1つ答えてください。なければ −1 です。

- N ≤ 1000、M ≤ 2000

## 考え方

条件を満たす形は、**余計な辺のない輪**（閉路）です。

グラフの中で**一番短い閉路**を選べば、条件を満たします。もし余計な辺（近道）があれば、それを使ってもっと短い閉路が作れてしまい、「一番短い」ことに矛盾するからです。

### 一番短い閉路の見つけ方

それぞれの頂点 s から BFS をして、s に戻ってくる最短の道を求めます。1回が O(N+M) なので、全部で約300万回です。

閉路が1つもなければ −1 です。

## 小さい例で確認

入力
```text
4 5
1 2
2 3
3 1
1 4
4 3
```

出力
```text
3
1
2
3
```

1→2→3→1 は長さ3で、近道がありません。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)


def shortest_cycle(s):
    # s を通る一番短い閉路の頂点を返す
    before = [0] * (N + 1)
    queue = deque([s])
    while queue:
        v = queue.popleft()
        for u in graph[v]:
            if u == s:  # 戻ってきた
                cycle = [v]
                while v != s:
                    v = before[v]
                    cycle.append(v)
                return cycle[::-1]
            if before[u] == 0:
                before[u] = v
                queue.append(u)
    return None


best = None
for s in range(1, N + 1):
    cycle = shortest_cycle(s)
    if cycle and (best is None or len(cycle) < len(best)):
        best = cycle

if best is None:
    print(-1)
else:
    print(len(best))
    for v in best:
        print(v)
```

計算量：O(N(N + M))

## 間違えやすいところ

- 適当に見つけた閉路では、近道の辺が残っていることがあります。

## 覚えておきたいこと

**一番短い閉路には、近道がない**。
