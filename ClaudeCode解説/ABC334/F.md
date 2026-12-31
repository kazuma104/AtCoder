# ABC334 F - Christmas Present 2

[問題ページ](https://atcoder.jp/contests/abc334/tasks/abc334_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直前にもどった場所を、範囲の最小値で選ぶ**

## 問題の要約

サンタさんが、番号順に N 人の子供の家へプレゼントを配ります。1度に K 個まで持てて、なくなったら自分の家にもどって補充します。移動距離の最小値を求めてください。

- N ≤ 2×10^5

## 考え方

`dp[i]` = 子供 i まで配り終わって、自分の家にもどったときの、最小の距離とします。

最後に家を出てから、子供 `j+1, j+2, …, i` に配ったとすると（個数 `i − j` は K 以下）、

```
dp[i] = min_{i−K ≤ j < i} ( dp[j] + （家から j+1） + （j+1 から i まで順に回る距離） + （i から家） )
```

です。順に回る距離は、累積和 `D` を使えば `D[i] − D[j+1]` と書けます。だから、

```
g(j) = dp[j] + （家から j+1） − D[j+1]
dp[i] = min g(j) + D[i] + （i から家）
```

となり、「直前の K 個の中の g の最小値」が必要です。これは、両端キュー（deque）を使う**スライド最小値**で、全体 O(N) で求まります。

## 小さい例で確認

入力
```text
3 2
1 1
3 1
1 2
3 2
```

出力
```text
9.236067977499790
```

1人目に配ってもどり、2人目と3人目に続けて配ります。

## コード

```python
import sys
from collections import deque
from math import hypot


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K, sx, sy = data[:4]
    X = data[4::2]
    Y = data[5::2]
    home = [hypot(x - sx, y - sy) for x, y in zip(X, Y)]
    D = [0.0]
    for i in range(1, N):
        D.append(D[-1] + hypot(X[i] - X[i - 1], Y[i] - Y[i - 1]))
    # 子供を 0 から数える。dp = 子供 i-1 まで配り終わった最小の距離
    dp = 0.0
    window = deque()  # (j, g(j))。g は小さい順
    for i in range(N):
        g = dp + home[i] - D[i]
        while window and window[-1][1] >= g:
            window.pop()
        window.append((i, g))
        if window[0][0] <= i - K:
            window.popleft()
        dp = window[0][1] + D[i] + home[i]
    print(f"{dp:.15f}")


main()
```

計算量：O(N)

## 間違えやすいところ

- 範囲から出た古いものを、忘れずに取り除きます。

## 覚えておきたいこと

「直前の K 個の最小値」を使う DP は、**スライド最小値**で O(N) になる。
