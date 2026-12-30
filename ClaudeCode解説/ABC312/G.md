# ABC312 G - Avoid Straight Line

[問題ページ](https://atcoder.jp/contests/abc312/tasks/abc312_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一直線に並ぶ3つを引く**

## 問題の要約

木の3つの頂点 (i, j, k)（i < j < k）のうち、3つ全部を通る道がないものは何通りですか。

- N ≤ 2×10^5

## 考え方

「一本の道の上に並んでいる3つ」を数えて、全部の組 `N(N−1)(N−2) ÷ 6` から引きます。

一直線に並ぶ3つには、**真ん中の頂点**が1つだけあります。真ん中を v とすると、ほかの2つは、v を取り除いてできるかたまりのうち、**違う2つ**のかたまりにあります。

v のまわりのかたまりの大きさを `s_1, s_2, …` とすると、組の数は `s_1 s_2 + s_1 s_3 + …` です。前から順に、「今までの大きさの合計 × 次の大きさ」を足していけば求まります。

かたまりの大きさは、それぞれの子の部分木の大きさと、親の側の `N − （v の部分木の大きさ）` です。

## 小さい例で確認

入力
```text
5
5 4
1 2
1 4
3 2
```

出力
```text
0
```

全部が一本の道に並んでいます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * (N + 1)
    ans = N * (N - 1) * (N - 2) // 6
    for v in reversed(order):
        total = 0
        for u in graph[v]:
            if u != parent[v]:
                ans -= total * size[u]
                total += size[u]
        ans -= total * (N - 1 - total)
        size[v] = total + 1
    print(ans)


main()
```

計算量：O(N)

## 間違えやすいところ

- 親の側のかたまりも忘れずに数えます。

## 覚えておきたいこと

木の上の「一直線の3点」は、**真ん中の頂点**を決めて数える。
