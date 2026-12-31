# ABC487 F - Uninchet

[問題ページ](https://atcoder.jp/contests/abc487/tasks/abc487_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辺をどちらの頂点でぬるかを決める、木の DP**

## 問題の要約

N 頂点の木があります。コスト C_v を払うと、頂点 v につながる辺を K 本まで黒くぬれます（何回でもできる）。全部の辺を黒くする最小のコストを求めてください。

- N ≤ 2×10^5

## 考え方

辺ごとに、どちらのはしの頂点でぬるかを決めます。頂点 v が x 本をぬるなら、コストは `C_v × ⌈x ÷ K⌉` です。

頂点 1 を根として、

- `outside[v]` = 親への辺を v が**ぬらない**ときの、v の部分木の最小コスト
- `inside[v]` = 親への辺も v が**ぬる**ときの、最小コスト

とします。子 c への辺について、

- c がぬる：`inside[c]`
- v がぬる：`outside[c]`

です。v がぬると、`inside[c] − outside[c]` だけ得をします。だから、v が x 本をぬるなら、**得が大きい順に x 本**を選びます。

全部の x について調べ、

```
Σ inside − （大きい方から x 個の得） + C_v × ⌈x ÷ K⌉
```

の最小が outside[v] です。inside[v] は、⌈(x + 1) ÷ K⌉ にしたものです。

## 小さい例で確認

入力
```text
4 2
1 2
1 3
1 4
3 1 5 5
```

出力
```text
4
```

頂点 1 で 2 本、頂点 2 で 1 本をぬります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 * N, 2):
        graph[data[i]].append(data[i + 1])
        graph[data[i + 1]].append(data[i])
    C = [0] + data[2 * N:]
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    outside = [0] * (N + 1)
    inside = [0] * (N + 1)
    for v in reversed(order):
        base = 0
        gain = []
        for u in graph[v]:
            if u != parent[v]:
                base += inside[u]
                gain.append(inside[u] - outside[u])
        gain.sort(reverse=True)
        a, b = base, base + C[v]
        for x, g in enumerate(gain, 1):
            base -= g
            a = min(a, base + C[v] * ((x + K - 1) // K))
            b = min(b, base + C[v] * (x // K + 1))
        outside[v], inside[v] = a, b
    print(outside[1])


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 1つの頂点を何回も選べます。コストは、K 本ごとに 1 回分です。

## 覚えておきたいこと

「辺をどちらの頂点が受け持つか」は、**親への辺を受け持つか**を状態にした木の DP。
