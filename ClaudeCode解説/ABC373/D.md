# ABC373 D - Hidden Weights

[問題ページ](https://atcoder.jp/contests/abc373/tasks/abc373_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つを 0 と決めて、辺をたどって決めていく**

## 問題の要約

有向グラフの辺 (u, v, w) ごとに、`x_v − x_u = w` となるように、頂点に整数を書いてください（必ずできる）。

- N, M ≤ 2×10^5

## 考え方

1つの頂点の値を決めれば、辺をたどって、つながっている頂点の値が全部決まります。

- u から v へ進むとき：`x_v = x_u + w`
- v から u へ逆に進むとき：`x_u = x_v − w`

そこで、辺を両方向に進めるようにして（逆向きは −w）、まだ決まっていない頂点を 0 と決めて、**幅優先探索**で広げます。つながっていないかたまりごとに、これをくり返します。

必ずできることが約束されているので、矛盾は調べなくてよいです。

## 小さい例で確認

入力
```text
3 3
1 2 2
3 2 3
1 3 -1
```

出力
```text
（省略）答えは何通りもあります。
```

x_1 = 0 とすると、x_2 = 2、x_3 = −1 です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, -w))
x = [None] * (N + 1)
for s in range(1, N + 1):
    if x[s] is not None:
        continue
    x[s] = 0
    queue = [s]
    for v in queue:
        for u, w in graph[v]:
            if x[u] is None:
                x[u] = x[v] + w
                queue.append(u)
print(*x[1:])
```

計算量：O(N + M)

## 間違えやすいところ

- グラフがつながっていないこともあります。

## 覚えておきたいこと

差だけが決まっているときは、**1つを 0 にして、たどって決める**。
