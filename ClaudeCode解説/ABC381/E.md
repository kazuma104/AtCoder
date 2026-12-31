# ABC381 E - 11/22 Subsequence

[問題ページ](https://atcoder.jp/contests/abc381/tasks/abc381_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中の / を二分探索で選ぶ**

## 問題の要約

`1`, `2`, `/` の文字列 S があります。区間 [L, R] ごとに、文字を選んで（続いていなくてよい）「1 が n 個、/ が1個、2 が n 個」の形を作るとき、一番長い長さを答えてください（作れなければ 0）。

- N, Q ≤ 10^5

## 考え方

真ん中の `/` の場所 m を決めると、

- 左の 1 の個数 `a(m)` = L〜m の 1 の個数
- 右の 2 の個数 `b(m)` = m〜R の 2 の個数

の小さい方が n です。長さは `2n + 1` です。

m を右に動かすと、a は増え、b は減ります。だから、`min(a, b)` が一番大きいのは、**a と b の大小が入れかわる所**の、前か後ろです。

区間の中の `/` の中で、「a(m) ≥ b(m) となる最初のもの」を**二分探索**で見つけ、それと、その1つ前の `/` を調べます。

個数は、累積和ですぐに分かります。

## 小さい例で確認

入力
```text
12 3
111/212/1122
1 7
9 10
4 8
```

出力
```text
5
0
1
```

1つ目は 11/22 が作れます。3つ目（/212/）では、/ だけです。

## コード

```python
import sys
from bisect import bisect_left, bisect_right
input = sys.stdin.readline


def main():
    N, Q = map(int, input().split())
    S = input().strip()
    ones = [0] * (N + 1)
    twos = [0] * (N + 1)
    slashes = []
    for i, c in enumerate(S, 1):
        ones[i] = ones[i - 1] + (c == "1")
        twos[i] = twos[i - 1] + (c == "2")
        if c == "/":
            slashes.append(i)
    # a(m) >= b(m) は、ones[m] + twos[m] >= ones[L-1] + twos[R] と同じ
    both = [ones[m] + twos[m] for m in slashes]
    out = []
    for _ in range(Q):
        L, R = map(int, input().split())
        l, r = bisect_left(slashes, L), bisect_right(slashes, R)
        if l == r:
            out.append(0)
            continue
        k = bisect_left(both, ones[L - 1] + twos[R], l, r)
        n = 0
        for i in (k - 1, k):
            if l <= i < r:
                m = slashes[i]
                n = max(n, min(ones[m] - ones[L - 1], twos[R] - twos[m]))
        out.append(2 * n + 1)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- `/` がない区間の答えは 0、`/` だけなら 1 です。

## 覚えておきたいこと

「増えるもの」と「減るもの」の小さい方の最大は、**入れかわる所を二分探索**する。
