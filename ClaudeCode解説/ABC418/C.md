# ABC418 C - Flush

[問題ページ](https://atcoder.jp/contests/abc418/tasks/abc418_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：どの味も B − 1 個までだったら負ける**

## 問題の要約

味 i のティーバッグが A_i 個あります。x 個を宣言すると、相手が x 個を選んで渡し、その中に同じ味が b 個あれば勝ちです。相手は負けさせようとします。b ごとに、必ず勝てる x の最小を求めてください（できなければ −1）。

- N, Q ≤ 3×10^5

## 考え方

相手は、どの味も `b − 1` 個以下になるように渡そうとします。そのように渡せる最大の個数は、

```
Σ min(A_i, b − 1)
```

これより1個多ければ、必ずどれかの味が b 個になります。だから、答えはこの値 + 1 です。どの味も b 個に足りないときは −1 です。

A を小さい順に並べ、累積和を作ります。`b − 1` 以下の A は全部足し、それより大きいものは `b − 1` 個ずつです。境目は**二分探索**で探します。

## 小さい例で確認

入力
```text
4 3
8 13 9 8
5
13
14
```

出力
```text
17
38
-1
```

b = 5 なら、4 × 4 + 1 = 17 です。

## コード

```python
import sys
from bisect import bisect_left
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = sorted(data[2:2 + N])
    total = [0] + list(accumulate(A))
    out = []
    for b in data[2 + N:]:
        if A[-1] < b:
            out.append(-1)
        else:
            k = bisect_left(A, b)
            out.append(total[k] + (N - k) * (b - 1) + 1)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 一番多い味だけを見ても、答えは求まりません。

## 覚えておきたいこと

「必ず〜になる最小の個数」は、**ならない最大の個数 + 1**。
