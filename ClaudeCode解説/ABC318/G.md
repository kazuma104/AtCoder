# ABC318 G - Typical Path Problem

[問題ページ](https://atcoder.jp/contests/abc318/tasks/abc318_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：B から見て、A と C の共通の関所があるか**

## 問題の要約

つながったグラフの頂点 A, B, C について、A から B を通って C へ行く、同じ頂点を2度通らない道があるか判定してください。

- N, M ≤ 2×10^5

## 考え方

言いかえると、「B から A への道」と「B から C への道」を、**B 以外で頂点が重ならないように**選べるか、ということです。

選べないのは、B 以外のある頂点 v（A や C 自身でもよい）が、「B から A への道も、B から C への道も、**必ず通る関所**」になっているときだけです（メンガーの定理）。

### 関所を見つける

B を根にして深さ優先探索をします。`number[v]` を訪れた順の番号、`low[v]` を「v の部分木から、もどる辺を1本使って行ける、一番小さい番号」とします。

根から A への木の道の上の頂点 v と、その下の子 c について、`low[c] ≥ number[v]` なら、c より下から v より上へ、v を通らずに行く方法がありません。だから、v は A の関所です。A 自身も A の関所です。

A の関所の集合と、C の関所の集合を求め、B 以外に共通のものがあれば No、なければ Yes です。

## 小さい例で確認

入力
```text
6 7
1 3 2
1 2
1 5
2 3
2 5
2 6
3 4
4 5
```

出力
```text
Yes
```

1 → 5 → 4 → 3 → 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, A, B, C = data[:5]
    graph = [[] for _ in range(N + 1)]
    for i in range(5, 5 + 2 * M, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    number = [-1] * (N + 1)
    low = [0] * (N + 1)
    parent = [0] * (N + 1)
    order = []
    stack = [(B, 0)]
    while stack:
        v, p = stack.pop()
        if number[v] >= 0:
            continue
        number[v] = len(order)
        parent[v] = p
        order.append(v)
        for u in graph[v]:
            if number[u] < 0:
                stack.append((u, v))
    for v in reversed(order):
        x = number[v]
        for u in graph[v]:
            if parent[u] == v:
                x = min(x, low[u])
            elif u != parent[v]:
                x = min(x, number[u])
        low[v] = x

    def gates(v):  # B から v への道の関所
        result = {v}
        while parent[v]:
            p = parent[v]
            if low[v] >= number[p]:
                result.add(p)
            v = p
        result.discard(B)
        return result

    print("No" if gates(A) & gates(C) else "Yes")


main()
```

計算量：O(N + M)

## 間違えやすいところ

- A 自身が「B から C への関所」になっている場合も No です。

## 覚えておきたいこと

「重ならない2本の道があるか」は、**必ず通る頂点（関節点）**で判定する。
