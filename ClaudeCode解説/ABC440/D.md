# ABC440 D - Forbidden List 2

[問題ページ](https://atcoder.jp/contests/abc440/tasks/abc440_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：リストの数を飛ばした分だけ、答えが後ろにずれる**

## 問題の要約

違う整数 N 個のリスト A があります。Q 回、「X 以上で、リストにない整数のうち、小さい方から Y 番目」を答えてください。

- N, Q ≤ 3×10^5

## 考え方

リストがなければ、答えは `X + Y − 1` です。リストの数を1つ飛ばすたびに、答えは1つ後ろにずれます。

A を小さい順に並べ、X 以上の最初の数を s 番目（0 から数える）とします。s 番目から数えて、c 個を飛ばすなら、答えは `X + Y − 1 + c` です。

i 番目の数を飛ばすのは、「それまでに `i − s` 個飛ばした答え `X + Y − 1 + (i − s)`」が `A_i` 以上のとき、つまり

```
A_i − i ≤ X + Y − 1 − s
```

のときです。`A_i − i` は、i が増えると減らないので、**二分探索**で、飛ばす個数がすぐに分かります。

## 小さい例で確認

入力
```text
4 3
3 5 6 10
1 3
5 1
4 4
```

出力
```text
4
7
9
```

1 以上でリストにないのは 1, 2, 4, … で、3 番目は 4 です。

## コード

```python
import sys
from bisect import bisect_left, bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = sorted(data[2:2 + N])
    B = [a - i for i, a in enumerate(A)]
    out = []
    for q in range(2 + N, 2 + N + 2 * Q, 2):
        x, y = data[q], data[q + 1]
        s = bisect_left(A, x)
        last = x + y - 1
        out.append(last + bisect_right(B, last - s) - s)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 答えの場所がまたリストの数になることがあるので、1回ずらすだけでは足りません。

## 覚えておきたいこと

「ない数の k 番目」は、**`A_i − i`（i 番目までにある、ない数の個数）**で二分探索。
