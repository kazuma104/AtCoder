# ABC221 F - Diameter set

[問題ページ](https://atcoder.jp/contests/abc221/tasks/abc221_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直径の真ん中から数える**

## 問題の要約

木の頂点を2つ以上選んで赤く塗ります。どの2つの赤い頂点の距離も、木の直径 D と同じになる塗り方は何通りですか（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

直径（一番遠い2点の道）の**真ん中**を考えます。どの直径も、必ず同じ真ん中を通ります。

### D が偶数のとき

真ん中は1つの頂点 c です。赤い頂点は全部、c から距離 `D ÷ 2` にあります。2つの距離が D になるのは、c から見て**違う枝**にあるときです。

だから、枝ごとに「選ばない」か「1つ選ぶ」かなので、距離 D÷2 の頂点が k 個ある枝では `k + 1` 通りです。全部掛けて、「1つも選ばない」1通りと「1つだけ選ぶ」場合を引きます。

### D が奇数のとき

真ん中は1本の辺です。両側から1つずつ選ぶことになるので、`(片側の個数) × (もう片側の個数)` です。

### 直径の見つけ方

どこかの頂点から一番遠い頂点 p を探し、p から一番遠い頂点 q を探すと、p と q の間が直径です。

## 小さい例で確認

入力
```text
4
1 2
1 3
1 4
```

出力
```text
4
```

直径2、真ん中は頂点1。2×2×2 − 1 − 3 = 4 通りです。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
MOD = 998244353


def search(start, block=0):
    # block へは行かずに、start からの距離と親を調べる
    dist = [-1] * (N + 1)
    parent = [0] * (N + 1)
    dist[start] = 0
    order = [start]
    for v in order:
        for to in graph[v]:
            if dist[to] < 0 and to != block:
                dist[to] = dist[v] + 1
                parent[to] = v
                order.append(to)
    return dist, parent, order


p = search(1)[2][-1]
dist, parent, order = search(p)
q = order[-1]
D = dist[q]
center = q
for _ in range(D // 2):
    center = parent[center]

if D % 2 == 1:
    other = parent[center]
    a = search(center, other)[0].count(D // 2)
    b = search(other, center)[0].count(D // 2)
    print(a * b % MOD)
else:
    dist, parent, order = search(center)
    # 枝（center の子）ごとに、距離 D/2 の頂点を数える
    count = [1 if d == D // 2 else 0 for d in dist]
    for v in reversed(order):
        if dist[v] > 1:
            count[parent[v]] += count[v]
    ans = 1
    for to in graph[center]:
        ans = ans * (count[to] + 1) % MOD
    print((ans - 1 - dist.count(D // 2)) % MOD)
```

計算量：O(N)

## 間違えやすいところ

- D が奇数のときは、3つ以上を選ぶことはできません。

## 覚えておきたいこと

木の直径の問題は、**真ん中（頂点か辺）を根にして**考える。
