# ABC484 E - Subsegment Sum Finder

[問題ページ](https://atcoder.jp/contests/abc484/tasks/abc484_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和の差が L 以上 R 以下の組を数える**

## 問題の要約

数列 A の、続いた部分の中で、合計が L 以上 R 以下のものの個数を求めてください。

- N ≤ 3×10^5、A_i はマイナスもある

## 考え方

累積和を P とすると、続いた部分の合計は `P_j − P_i`（i < j）です。j を決めると、条件は

```
P_j − R ≤ P_i ≤ P_j − L
```

です。j を順に進めながら、「前に出てきた P_i の中で、この範囲にあるものの個数」を数えます。

A にマイナスがあるので、P は小さい順ではありません。そこで、P 全部を先に並べ替えて順位をつけ、順位を場所とする **BIT** に、出てきた個数を入れていきます。範囲のはしの順位は、二分探索で求まります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 1 2
1 -1 2
```

出力
```text
4
```

(1)、(2)、(-1, 2)、(1, -1, 2) です。

## コード

```python
import sys
from bisect import bisect_left, bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, L, R = data[0], data[1], data[2]
    P = [0]
    for a in data[3:]:
        P.append(P[-1] + a)
    order = sorted(P)
    size = N + 1
    bit = [0] * (size + 1)
    ans = 0
    for p in P:
        i = bisect_right(order, p - L)
        while i:
            ans += bit[i]
            i &= i - 1
        i = bisect_left(order, p - R)
        while i:
            ans -= bit[i]
            i &= i - 1
        i = bisect_left(order, p) + 1
        while i <= size:
            bit[i] += 1
            i += i & -i
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- P_0 = 0 も、最初に入れておきます。

## 覚えておきたいこと

続いた部分の合計は、**累積和の差**。範囲の個数は、順位と BIT で数える。
