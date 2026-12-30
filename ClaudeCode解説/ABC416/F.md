# ABC416 F - Paint Tree 2

[問題ページ](https://atcoder.jp/contests/abc416/tasks/abc416_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点が道のどこにあるかを状態にする、木の DP**

## 問題の要約

木の頂点に数が書かれています。重ならない道を K 本以下選び、通る頂点の数の合計を最大にしてください。

- N ≤ 2×10^5、K ≤ 5

## 考え方

葉の方から順に、部分木ごとに答えを求める**木の DP** です。頂点 v の状態を3つに分け、使った道の本数 k ごとに、合計の最大を持ちます。

- `a[k]`：v は、どの道にも入っていない
- `b[k]`：v は道に入っていて、まだ1本のばせる（子の側へ 0 本か 1 本つながっている）
- `c[k]`：v は道に入っていて、もうのばせない（子の側へ 2 本つながっている）

最初は `a[0] = 0`、`b[1] = A_v` です。

子 u を1つずつ合わせます。u の状態を `x[j]`（全部の中の最大）、`y[j]`（まだのばせる状態 = b）とすると、

- つながない：`a, b, c` に `x[j]` を足し、本数は `k + j`
- つなぐ：`b[k] + y[j]` が新しい b か c になる。2本の道が1本になるので、本数は `k + j − 1`

つなぐときは、もとの b が「子へ 0 本」か「1 本」かで行き先が違うので、b を2つに分けて持ちます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 1
5 2 1 3 4
1 2
2 3
2 4
4 5
```

出力
```text
14
```

1 → 2 → 4 → 5 の道で 5 + 2 + 3 + 4 = 14 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    A = [0] + data[2:2 + N]
    graph = [[] for _ in range(N + 1)]
    for i in range(2 + N, 3 * N, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    LOW = -(1 << 60)
    W = K + 1
    # dp[v] の 0 〜 K: 道に入っていない、W 〜: 子へ 0 本、2W 〜: 1 本、3W 〜: 2 本
    dp = [None] * (N + 1)
    for v in range(1, N + 1):
        now = [LOW] * (4 * W)
        now[0] = 0
        now[W + 1] = A[v]
        dp[v] = now
    for v in reversed(order):
        now = dp[v]
        p = parent[v]
        if p == 0:
            print(max(now))
            return
        up = dp[p]
        new = [LOW] * (4 * W)
        for j in range(W):
            x = max(max(now[j], now[W + j]), max(now[2 * W + j], now[3 * W + j]))
            y = max(now[W + j], now[2 * W + j])
            if x >= 0:  # つながない
                for s in range(0, 4 * W, W):
                    for k in range(W - j):
                        z = up[s + k] + x
                        if z > new[s + k + j]:
                            new[s + k + j] = z
            if y >= 0:  # つなぐ
                for s in (W, 2 * W):
                    for k in range(1, W - j + 1):
                        if k <= K:
                            z = up[s + k] + y
                            if z > new[s + W + k + j - 1]:
                                new[s + W + k + j - 1] = z
        dp[p] = new
        dp[v] = None


main()
```

計算量：O(N K²)

## 間違えやすいところ

- 1つの頂点だけの道も、1本の道です。

## 覚えておきたいこと

木の上の道を選ぶ DP は、**「その頂点から、まだのばせるか」**を状態にする。
