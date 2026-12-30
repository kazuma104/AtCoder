# ABC223 G - Vertex Deletion

[問題ページ](https://atcoder.jp/contests/abc223/tasks/abc223_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の頂点を根にしたマッチング**

## 問題の要約

木から頂点 i を取り除いても、最大マッチング（端点を共有しない辺の最大の本数）の大きさが変わらない頂点 i の個数を求めてください。

- N ≤ 2×10^5

## 考え方

### 言いかえ

「i を取り除いても変わらない」⇔「**i を使わない最大マッチングがある**」

### i が根のとき

木のマッチングは、葉の方から「まだ余っている子がいたら、その子と組む」という貪欲法で最大になります。このとき、

- 頂点 v が**余る** ⇔ v の子に、余っている頂点が1つもない

だから、「i を根にして、i が余る」ならば、i を使わない最大マッチングがあります。

### 全部の頂点を根にする

頂点 1 を根にして、下から上へ `free[v]`（v の部分木だけで、v が余るか）を求めます。

次に、上から下へ、「v から見て、親の側の頂点 p が余るか」を求めます。p の隣の余っている頂点の数から、v の分を引いて 0 になれば、p は余ります。

頂点ごとに「隣で余っている頂点の数」が 0 なら、その頂点が答えに入ります。

## 小さい例で確認

入力
```text
3
1 2
2 3
```

出力
```text
2
```

最大マッチングは1。頂点1か3を取り除いても、もう1本の辺が残ります。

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

parent = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            order.append(to)

count = [0] * (N + 1)  # 隣で余っている頂点の数
free = [False] * (N + 1)
for v in reversed(order):  # 下から上へ
    free[v] = count[v] == 0
    if free[v]:
        count[parent[v]] += 1

for v in order[1:]:  # 上から下へ
    p = parent[v]
    others = count[p] - (1 if free[v] else 0)  # v を除いた数
    if others == 0:  # 親が余っている
        count[v] += 1

print(count[1:].count(0))
```

計算量：O(N)

## 間違えやすいところ

- 頂点ごとに最大マッチングを計算し直すと O(N²) になります。

## 覚えておきたいこと

木の「余っている子がいたら組む」貪欲法 + **全方位木 DP**。
