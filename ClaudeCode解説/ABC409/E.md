# ABC409 E - Pair Annihilation

[問題ページ](https://atcoder.jp/contests/abc409/tasks/abc409_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辺ごとに、必ず通る個数を考える**

## 問題の要約

木の頂点 i に、x_i が正なら陽電子が x_i 個、負なら電子が −x_i 個あります（全部の合計は 0）。1個を辺 j に沿って動かすとエネルギーが w_j かかり、陽電子と電子は出会うと消えます。全部を消すためのエネルギーの最小を求めてください。

- N ≤ 10^5

## 考え方

1本の辺を見ると、木は2つの部分に分かれます。片方の部分の x の合計が s なら、そこでは |s| 個が余るので、その辺を **|s| 個は必ず通る**必要があります。

逆に、葉の方から順に、余ったものを親へ送っていけば、どの辺もちょうど |s| 個だけで済みます。

だから、答えは、全部の辺についての `|部分木の x の合計| × w` の合計です。

## 小さい例で確認

入力
```text
4
-3 2 0 1
1 2 2
1 3 1
1 4 3
```

出力
```text
7
```

2×2 + 0×1 + 1×3 = 7 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    x = [0] + data[1:N + 1]
    graph = [[] for _ in range(N + 1)]
    for i in range(N + 1, 4 * N - 2, 3):
        u, v, w = data[i:i + 3]
        graph[u].append((v, w))
        graph[v].append((u, w))
    parent = [0] * (N + 1)
    weight = [0] * (N + 1)
    order = [1]
    for v in order:
        for u, w in graph[v]:
            if u != parent[v]:
                parent[u] = v
                weight[u] = w
                order.append(u)
    ans = 0
    for v in reversed(order):  # 葉の方から
        ans += abs(x[v]) * weight[v]
        x[parent[v]] += x[v]
    print(ans)


main()
```

計算量：O(N)

## 間違えやすいところ

- どの陽電子とどの電子を組にするかは、考えなくてよいです。

## 覚えておきたいこと

木の上の移動の合計は、**辺ごとに「何個が通るか」**を数える。
