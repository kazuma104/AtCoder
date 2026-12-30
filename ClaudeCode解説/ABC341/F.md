# ABC341 F - Breakdown

[問題ページ](https://atcoder.jp/contests/abc341/tasks/abc341_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：軽い頂点から順に、ナップサック**

## 問題の要約

グラフの頂点 x からコマを1個取り除き、隣の頂点の集合 S（重みの合計が W_x より小さいもの）に1個ずつコマを置きます。操作の回数の最大を求めてください。

- N, M, W_i ≤ 5000

## 考え方

コマは、ほかのコマと関係なく動きます。だから、`f(x)` = 「頂点 x にある1個のコマから、最大で何回の操作ができるか」を求め、`Σ A_x × f(x)` を答えます。

```
f(x) = 1 + max_S Σ_{y ∈ S} f(y)    （S の重みの合計 < W_x）
```

S に入る頂点は、重みが W_x より小さいものだけです。だから、**重みの小さい頂点から順に** f を計算すれば、必要な f はもう求まっています。

max の部分は、隣の頂点を「重み W_y、価値 f(y) の品物」とする**ナップサック問題**です（容量は W_x − 1）。

品物の数は、全部の頂点を合わせても `2M` 個なので、`2M × 5000` = 5000万回です。numpy で計算します。

## 小さい例で確認

入力
```text
4 3
1 2
2 3
3 4
1 2 3 4
1 1 1 1
```

出力
```text
10
```

f は 1, 2, 3, 4 です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    W = data[2 + 2 * M:2 + 2 * M + N]
    A = data[2 + 2 * M + N:]
    graph = [[] for _ in range(N)]
    for i in range(2, 2 + 2 * M, 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)
    f = [0] * N
    for x in sorted(range(N), key=lambda x: W[x]):
        dp = np.zeros(W[x], dtype=np.int64)  # dp[c] = 重み c 以下での最大
        for y in graph[x]:
            if W[y] < W[x]:
                w = W[y]
                dp[w:] = np.maximum(dp[w:], dp[:-w] + f[y])
        f[x] = 1 + int(dp[-1])
    print(sum(a * b for a, b in zip(A, f)))


main()
```

計算量：O(M × W の最大)

## 間違えやすいところ

- 重みの合計は「W_x より小さい」で、等しいものは選べません。

## 覚えておきたいこと

コマが別々に動くなら、**1個のコマの答え × 個数**。順番は、重みの小さい方から。
