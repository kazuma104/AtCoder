# ABC335 E - Non-Decreasing Colorful Path

[問題ページ](https://atcoder.jp/contests/abc335/tasks/abc335_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい値の頂点から順に、種類数を広げる**

## 問題の要約

N 頂点 M 辺のグラフの頂点に、整数 A_v が書いてあります。頂点 1 から N への道のうち、通る数が小さくならない（同じか大きくなる）ものについて、通る数の種類数の最大を求めてください（なければ 0）。

- N, M ≤ 2×10^5

## 考え方

`dp[v]` = v まで来たときの、種類数の最大とします（行けないなら 0）。

- A の値が違う辺：小さい方 → 大きい方だけ通れて、種類が1つ増える
- A の値が同じ辺：どちらにも通れて、種類は増えない

### 同じ値でつながる頂点は、まとめる

同じ値の辺でつながった頂点は、自由に行き来できるので、dp の値も同じです。そこで、**UnionFind** で1つにまとめます。

まとめると、残りの辺は小さい値から大きい値への向きだけになるので、輪がありません。辺を「始点の A の値」の小さい順に処理すれば、始点の dp はもう決まっています。

## 小さい例で確認

入力
```text
5 6
10 20 30 40 50
1 2
1 3
2 5
3 4
3 5
4 5
```

出力
```text
4
```

1 → 3 → 4 → 5 で、4種類です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = [0] + data[2:2 + N]
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    edges = []
    for i in range(2 + N, 2 + N + 2 * M, 2):
        u, v = data[i], data[i + 1]
        if A[u] == A[v]:
            parent[find(u)] = find(v)
        elif A[u] < A[v]:
            edges.append((A[u], u, v))
        else:
            edges.append((A[v], v, u))
    edges.sort()
    dp = [0] * (N + 1)
    dp[find(1)] = 1
    for _, u, v in edges:
        u, v = find(u), find(v)
        if dp[u] > 0 and dp[u] + 1 > dp[v]:
            dp[v] = dp[u] + 1
    print(dp[find(N)])


main()
```

計算量：O(M log M)

## 間違えやすいところ

- 頂点 1 から行けない頂点の dp は 0 のままにして、そこからは広げません。

## 覚えておきたいこと

「小さい順にしか進めない」グラフは、**同じ値をまとめて、値の順に DP**。
