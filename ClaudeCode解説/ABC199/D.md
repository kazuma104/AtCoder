# ABC199 D - RGB Coloring 2

[問題ページ](https://atcoder.jp/contests/abc199/tasks/abc199_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながっている順に塗る**

## 問題の要約

N 頂点のグラフを赤・緑・青で塗ります。隣り合う頂点が違う色になる塗り方は何通りですか。

- N ≤ 20

## 考え方

`3^20` = 約35億通りを全部試すことはできません。

そこで、**つながっている順**に塗ります。すでに塗った頂点の隣を塗るときは、使える色は多くても**2色**です。すると、`3 × 2^19` = 約157万通りになります。

連結成分ごとに塗り方を数え、全部掛け合わせます。

さらに、最初の頂点を赤と決めて、最後に3倍すれば、もっと速くなります。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
```

出力
```text
12
```

3 × 2 × 2 = 12 通りです。

## コード

```python
N, M = map(int, input().split())
graph = [[] for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a - 1].append(b - 1)
    graph[b - 1].append(a - 1)

color = [0] * N  # 0 はまだ塗っていない


def paint(order, i):
    if i == len(order):
        return 1
    v = order[i]
    used = {color[to] for to in graph[v]}
    ways = 0
    for c in (1, 2, 3):
        if c not in used:
            color[v] = c
            ways += paint(order, i + 1)
    color[v] = 0
    return ways


seen = [False] * N
ans = 1
for start in range(N):
    if seen[start]:
        continue
    order = [start]  # つながっている順
    seen[start] = True
    for v in order:
        for to in graph[v]:
            if not seen[to]:
                seen[to] = True
                order.append(to)
    color[start] = 1  # 最初は赤に決めて、3倍する
    ans *= 3 * paint(order, 1)
print(ans)
```

計算量：O(2^N × N)

## 間違えやすいところ

- 番号順に塗ると、隣が塗られていない頂点ばかりになり、3色とも試すことになります。

## 覚えておきたいこと

塗り分けは、**塗った頂点の隣から**順に決めると選択肢が減る。
