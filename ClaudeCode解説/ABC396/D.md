# ABC396 D - Minimum XOR Path

[問題ページ](https://atcoder.jp/contests/abc396/tasks/abc396_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：10 頂点なので、全部の道を試す**

## 問題の要約

N 頂点のグラフの辺に、整数が書いてあります。頂点 1 から N への、同じ頂点を2回通らない道のうち、辺の数の XOR の最小を求めてください。

- N ≤ 10

## 考え方

XOR は、足し算と違って、途中で小さくても最後が小さいとは限りません。だから、最短経路の方法は使えません。

N ≤ 10 なので、同じ頂点を通らない道は、多くても `8! × e` ≒ 11万通りです。**深さ優先探索**で全部試せます。

今いる頂点、通った頂点の集合、今までの XOR を持って進みます。

## 小さい例で確認

入力
```text
4 4
1 2 3
2 4 5
1 3 4
3 4 7
```

出力
```text
3
```

1 → 3 → 4 で 4 XOR 7 = 3 です。

## コード

```python
N, M = map(int, input().split())
graph = [[] for _ in range(N)]
for _ in range(M):
    u, v, w = map(int, input().split())
    graph[u - 1].append((v - 1, w))
    graph[v - 1].append((u - 1, w))
best = 1 << 60
seen = [False] * N


def dfs(v, value):
    global best
    if v == N - 1:
        best = min(best, value)
        return
    seen[v] = True
    for u, w in graph[v]:
        if not seen[u]:
            dfs(u, value ^ w)
    seen[v] = False


dfs(0, 0)
print(best)
```

計算量：O(N! に近い数)（N = 10 で約11万通り）

## 間違えやすいところ

- もどるときに、`seen` を元にもどします。

## 覚えておきたいこと

頂点が 10 個くらいなら、**全部の道を試せる**。
