# ABC472 E - Odd Cycle

[問題ページ](https://atcoder.jp/contests/abc472/tasks/abc472_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ深さ同士の辺から、2本の道をさかのぼる**

## 問題の要約

つながった単純なグラフから、頂点の数が奇数の閉路を1つ見つけてください（なければ −1。頂点と辺の合計は 2×10^5 以下）。

## 考え方

頂点 1 から**幅優先探索**をし、頂点の深さ（距離）を求めます。辺の両はしの深さの差は、0 か 1 です。

- 深さが**同じ**2頂点 u, v を結ぶ辺がある：u と v から、親を1つずつさかのぼると、いつか同じ頂点 x で合う。同じ回数さかのぼるので、`u → x → v → u` は、辺の数が奇数の閉路になる
- 1つもない：深さの偶奇で頂点を2色に塗ると、どの辺も違う色を結ぶ。閉路の長さは、必ず偶数

合うまで同時にさかのぼるので、途中の頂点は重なりません。

## 小さい例で確認

入力
```text
2
4 4
1 2
2 3
3 4
4 1
3 3
1 2
2 3
3 1
```

出力
```text
-1
3
2 1 3
```

2つ目は、深さ 1 の 2 と 3 が辺で結ばれています。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        p += 2
        graph = [[] for _ in range(N + 1)]
        for i in range(p, p + 2 * M, 2):
            graph[data[i]].append(data[i + 1])
            graph[data[i + 1]].append(data[i])
        depth = [-1] * (N + 1)
        parent = [0] * (N + 1)
        depth[1] = 0
        queue = [1]
        for v in queue:
            for u in graph[v]:
                if depth[u] < 0:
                    depth[u] = depth[v] + 1
                    parent[u] = v
                    queue.append(u)
        for i in range(p, p + 2 * M, 2):
            u, v = data[i], data[i + 1]
            if depth[u] == depth[v]:
                left, right = [u], [v]
                while u != v:
                    u, v = parent[u], parent[v]
                    left.append(u)
                    right.append(v)
                right.pop()  # 合った頂点は 1 回だけ
                cycle = left + right[::-1]
                out.append(str(len(cycle)))
                out.append(" ".join(map(str, cycle)))
                break
        else:
            out.append("-1")
        p += 2 * M
    print("\n".join(out))


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 合った頂点を2回入れないようにします。

## 覚えておきたいこと

奇数の閉路は、**幅優先探索で、同じ深さを結ぶ辺**。なければ2色に塗れる。
