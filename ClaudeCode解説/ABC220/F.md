# ABC220 F - Distance Sums 2

[問題ページ](https://atcoder.jp/contests/abc220/tasks/abc220_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣に移ると変わる分だけ**

## 問題の要約

木の全部の頂点 i について、「i からほかの全部の頂点への距離の合計」を求めてください。

- N ≤ 2×10^5

## 考え方

まず、頂点 1 についての合計を求めます。これは、深さの合計です。

次に、頂点 p の答えから、その子 c の答えを計算します。基準を p から c に動かすと、

- c の部分木の頂点（size[c] 個）は、**1 ずつ近く**なる
- それ以外の頂点（N − size[c] 個）は、**1 ずつ遠く**なる

だから

```
答え[c] = 答え[p] − size[c] + (N − size[c])
```

根から順に計算すれば、全部の答えが O(N) で求まります。これを**全方位木 DP**（リルート）といいます。

## 小さい例で確認

入力
```text
3
1 2
2 3
```

出力
```text
3
2
3
```

頂点1は 1+2 = 3、頂点2は 1+1 = 2 です。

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
depth = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            depth[to] = depth[v] + 1
            order.append(to)

size = [1] * (N + 1)
for v in reversed(order[1:]):
    size[parent[v]] += size[v]

ans = [0] * (N + 1)
ans[1] = sum(depth)
for v in order[1:]:
    ans[v] = ans[parent[v]] + N - 2 * size[v]
print("\n".join(map(str, ans[1:])))
```

計算量：O(N)

## 間違えやすいところ

- 全部の頂点から探索すると O(N²) になります。

## 覚えておきたいこと

「全部の頂点を根にした答え」は、**隣へ動かしたときの差**で計算する。
