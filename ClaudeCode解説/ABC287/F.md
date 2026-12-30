# ABC287 F - Components

[問題ページ](https://atcoder.jp/contests/abc287/tasks/abc287_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点を選ぶかどうかで、かたまりの数を数える**

## 問題の要約

N 頂点の木から頂点をいくつか選びます。選んだ頂点だけのグラフの、つながったかたまりの個数が x になる選び方を、x = 1〜N のそれぞれについて求めてください（998244353 で割った余り）。

- N ≤ 5000

## 考え方

頂点 v を根とする部分木について、

- `off[v][k]` = v を選ばず、かたまりが k 個の選び方の数
- `on[v][k]` = v を選び、かたまりが k 個の選び方の数

とします。子 c を1つずつ合わせていくとき、

- v を選ばない：子はどちらでもよく、個数はそのまま足す
- v を選ぶ：子が選ばれていたら、v と子が**1つにつながる**ので、個数が1減る

合わせる計算は「多項式の掛け算」です。部分木の大きさ同士の掛け算の合計は `N²` 以下になることが知られています（どの2頂点も、1回だけ組になるから）。

小さい方の長さだけループを回し、大きい方は numpy でまとめて計算すると、速く終わります。

## 小さい例で確認

入力
```text
3
1 2
2 3
```

出力
```text
6
1
0
```

かたまりが2個になるのは {1, 3} だけです。

## コード

```python
import sys
import numpy as np

MOD = 998244353


def multiply(f, g):
    if len(f) < len(g):
        f, g = g, f
    result = np.zeros(len(f) + len(g) - 1, dtype=np.int64)
    for i, x in enumerate(g.tolist()):  # 短い方でループ
        if x:
            result[i:i + len(f)] = (result[i:i + len(f)] + x * f) % MOD
    return result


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
    off = [np.array([1, 0], dtype=np.int64) for _ in range(N + 1)]
    on = [np.array([0, 1], dtype=np.int64) for _ in range(N + 1)]
    for v in reversed(order[1:]):  # 葉から順に、親へ合わせる
        p = parent[v]
        off[p] = multiply(off[p], (off[v] + on[v]) % MOD)
        joined = off[v].copy()
        joined[:-1] += on[v][1:]  # 親とつながって 1 個減る
        on[p] = multiply(on[p], joined % MOD)
        off[v] = on[v] = None
    ans = (off[1] + on[1]) % MOD
    print("\n".join(map(str, ans[1:].tolist())))


main()
```

計算量：O(N²)

## 間違えやすいところ

- 「何も選ばない」（0 個）は、答えに入りません。

## 覚えておきたいこと

木を分けて数える DP は、部分木の大きさまでで計算すれば、合計 **O(N²)**。
