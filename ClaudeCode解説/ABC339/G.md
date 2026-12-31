# ABC339 G - Smaller Sum

[問題ページ](https://atcoder.jp/contests/abc339/tasks/abc339_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値の順に並べた表を、段ごとに持つ**

## 問題の要約

数列 A があります。「L〜R 番目のうち、X 以下のものの合計」を Q 回答えてください。質問は、前の答えを使わないと分からない形で与えられます（後でまとめて処理することはできない）。

- N, Q ≤ 2×10^5

## 考え方

### ウェーブレット行列

A の値を、上のビットから順に見て、0 のものと 1 のものに分けて並べ替えていく表（**ウェーブレット行列**）を作ります。

まず、A の値を「小さい順の順位」（0〜N−1）に直します。順位は18ビットです。段ごとに、

- `zero[i]` = 前から i 個のうち、ビットが 0 のものの個数
- `total[i]` = 前から i 個のうち、ビットが 0 のものの値の合計

を持ちます。次の段では、ビットが 0 のものを前に、1 のものを後ろに、順番を変えずに並べます。

### 質問

「順位が k 未満のものの合計」を求めます（k は、X 以下の個数で、二分探索で分かる）。範囲 [l, r) を持って、上のビットから、

- k のビットが 1：ビットが 0 のものは全部 k より小さいので、合計を足す。範囲は 1 の方へ進む
- k のビットが 0：範囲は 0 の方へ進む

とします。1つの質問で 18 段です。

表は numpy で作り、質問では普通のリストを使います。

## 小さい例で確認

入力
```text
8
2 0 2 4 0 2 0 3
5
1 8 3
10 12 11
3 3 2
3 6 5
12 0 11
```

出力
```text
9
2
0
8
5
```

1つ目は全部のうち 3 以下の合計で、2+0+2+0+2+0+3 = 9 です。

## コード

```python
import sys
from bisect import bisect_right
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N = int(data[0])
    A = np.array(data[1:N + 1], dtype=np.int64)
    values = np.sort(A)
    rank = np.empty(N, dtype=np.int64)
    rank[np.argsort(A, kind="stable")] = np.arange(N)
    LOG = N.bit_length()
    levels = []
    for b in range(LOG - 1, -1, -1):
        is_zero = (rank >> b & 1) == 0
        zero = np.concatenate([[0], np.cumsum(is_zero)])
        total = np.concatenate([[0], np.cumsum(np.where(is_zero, values[rank], 0))])
        levels.append((b, zero.tolist(), total.tolist(), int(zero[-1])))
        rank = np.concatenate([rank[is_zero], rank[~is_zero]])
    values = values.tolist()
    Q = int(data[N + 1])
    out = []
    ans = 0
    p = N + 2
    for _ in range(Q):
        l = (int(data[p]) ^ ans) - 1
        r = int(data[p + 1]) ^ ans
        k = bisect_right(values, int(data[p + 2]) ^ ans)
        p += 3
        ans = 0
        for b, zero, total, zeros in levels:
            if k >> b & 1:
                ans += total[r] - total[l]
                l += zeros - zero[l]
                r += zeros - zero[r]
            else:
                l = zero[l]
                r = zero[r]
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 全部の順位が k 未満（k = N）のときも正しく計算できるように、ビットの数は N が入るだけ用意します。

## 覚えておきたいこと

「範囲の中で X 以下」を、その場で答えるには、**ウェーブレット行列**（やマージソート木）。
