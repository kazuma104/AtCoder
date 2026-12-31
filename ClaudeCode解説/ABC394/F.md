# ABC394 F - Alkane

[問題ページ](https://atcoder.jp/contests/abc394/tasks/abc394_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次数 4 の頂点を、子から 3 つ選ぶ木の DP**

## 問題の要約

木 T の部分グラフで、「どの頂点の次数も 1 か 4 で、次数 4 の頂点が1つ以上ある木（アルカン）」のうち、頂点数が最大のものの頂点数を求めてください（なければ −1）。

- N ≤ 2×10^5

## 考え方

木の DP をします。

`dp[v]` = v を次数 4 の頂点として使い、親ともつながる（つまり子を3つ選ぶ）ときの、v とその下の頂点数の最大

子 c を選ぶとき、c は、

- 次数 1（葉）として使う：1 個
- 次数 4 として使う：`dp[c]` 個（子が3つ以上あるときだけ）

の大きい方です。だから、`max(1, dp[c])` を子ごとに求め、**大きい順に3つ**足して、1 を足します。

答えの候補は、アルカンの一番上の頂点で場合分けします。

- 一番上が次数 4：子を **4つ**選ぶ。`1 + 大きい順に4つ`
- 一番上が次数 1（葉）：その下の v について `dp[v] + 1`（v に親があるとき）

## 小さい例で確認

入力
```text
9
1 2
2 3
3 4
4 5
2 6
2 7
3 8
3 9
```

出力
```text
8
```

2 と 3 を次数 4 として、8 頂点です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for a, b in zip(data[1::2], data[2::2]):
        graph[a].append(b)
        graph[b].append(a)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    dp = [1] * (N + 1)  # 次数 4 にできなければ、葉として 1
    best = -1
    for v in reversed(order):
        sizes = sorted([dp[u] for u in graph[v] if u != parent[v]], reverse=True)
        if len(sizes) >= 4:
            best = max(best, 1 + sum(sizes[:4]))
        if len(sizes) >= 3:
            dp[v] = 1 + sum(sizes[:3])
            if v != 1:
                best = max(best, dp[v] + 1)
    print(best)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 一番上の頂点が葉の場合を忘れないようにします。

## 覚えておきたいこと

次数が決まっている部分の木は、**親とつながる分を先に引いて**、子から必要な数だけ、大きい順に選ぶ。
