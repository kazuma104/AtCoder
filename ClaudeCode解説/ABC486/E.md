# ABC486 E - Increasing Walk

[問題ページ](https://atcoder.jp/contests/abc486/tasks/abc486_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辺を軽い順に加えて、頂点の値を直す**

## 問題の要約

重みのついた無向グラフで、辺の重みが真に増えていく歩道（同じ頂点を何回通ってもよい）の、重みの合計の最大を求めてください（テストケースは T 個、N と M の合計は 2×10^5 以下）。

## 考え方

```
dp[v] = 今までの（軽い）辺だけを使い、v で終わる歩道の、重みの合計の最大
```

辺を**軽い順**に見ます。辺 (u, v, c) を使うと、

```
dp[v] = max( dp[v], dp[u] + c )
dp[u] = max( dp[u], dp[v] + c )
```

どちらも、この辺を使う前の値で計算します。

同じ重みの辺は続けて使えません。だから、同じ重みの辺を**まとめて**見て、全部を前の値で計算してから、いっしょに書きこみます。

## 小さい例で確認

入力
```text
1
3 3
1 2 1
2 3 2
1 3 2
```

出力
```text
3
```

重み 2 の辺は、続けて使えません。1 → 2 → 3 で 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        p += 2
        U, V, C = data[p:p + 3 * M:3], data[p + 1:p + 3 * M:3], data[p + 2:p + 3 * M:3]
        p += 3 * M
        dp = [0] * (N + 1)
        wait = []  # 同じ重みの辺の結果
        before = 0
        for i in sorted(range(M), key=C.__getitem__):
            u, v, c = U[i], V[i], C[i]
            if c != before:
                for w, x in wait:
                    if x > dp[w]:
                        dp[w] = x
                wait = []
                before = c
            wait.append((v, dp[u] + c))
            wait.append((u, dp[v] + c))
        for w, x in wait:
            dp[w] = max(dp[w], x)
        print(max(dp))


main()
```

計算量：O(M log M)

## 間違えやすいところ

- 1本ずつすぐに書きこむと、同じ重みの辺を続けて使ってしまいます。

## 覚えておきたいこと

「増えていく」道は、**小さい順に辺を加える** DP。同じ値はまとめて処理する。
