# ABC362 F - Perfect Matching on a Tree

[問題ページ](https://atcoder.jp/contests/abc362/tasks/abc362_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重心を通る組を作る**

## 問題の要約

木の頂点を2つずつ組にします（N が奇数なら1つ余る）。組の距離の合計を最大にする組み方を1つ答えてください。

- N ≤ 2×10^5

## 考え方

### 最大はどれだけか

どんな頂点 c を選んでも、`距離(x, y) ≤ 距離(x, c) + 距離(c, y)` です。だから、合計は「c からの距離の合計」以下です。

全部の組が c を通れば、ちょうどこの値になり、最大です。

### 重心を使う

c を木の**重心**（取り除くと、どの部分も N/2 個以下になる頂点）にします。

重心の子ごとに、部分木の頂点を続けて並べます。1つの部分木は N/2 個以下なので、**半分だけ離れた2つ**を組にすれば、必ず違う部分木になり、重心を通ります。

- N が偶数：重心も列に入れて、i 番目と i + N/2 番目を組にする
- N が奇数：重心は（距離 0 なので）余らせて、残りの N − 1 個で同じことをする

## 小さい例で確認

入力
```text
4
1 2
2 3
2 4
```

出力
```text
（省略）答えは何通りもあります。
```

重心は 2 で、並びは 2, 1, 3, 4 などです。(2, 3), (1, 4) で合計 3 です。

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


def dfs_order(root):  # 部分木が続けて並ぶ順番と、親
    parent = [0] * (N + 1)
    order = []
    stack = [root]
    while stack:
        v = stack.pop()
        order.append(v)
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                stack.append(u)
    return order, parent


order, parent = dfs_order(1)
size = [1] * (N + 1)
center = 1
for v in reversed(order):  # 子から見て、初めて半分以上になる頂点が重心
    if 2 * size[v] >= N:
        center = v
        break
    size[parent[v]] += size[v]
order, _ = dfs_order(center)
if N % 2 == 1:
    order = order[1:]
half = N // 2
for i in range(half):
    print(order[i], order[i + half])
```

計算量：O(N)

## 間違えやすいところ

- 部分木の頂点が、続けて並んでいる必要があります。幅優先探索の順番では正しくなりません。

## 覚えておきたいこと

距離の合計を最大にする組は、**重心を通る組**。半分ずらして組にする。
