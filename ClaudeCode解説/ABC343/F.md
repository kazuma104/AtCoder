# ABC343 F - Second Largest Query

[問題ページ](https://atcoder.jp/contests/abc343/tasks/abc343_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1番目と2番目の値を、個数といっしょに持つ**

## 問題の要約

数列 A に対して、「A_p を x に変える」「l〜r の中で、2番目に大きい**値**の個数を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

**セグメント木**のそれぞれの区間に、4つの情報を持たせます。

- 1番大きい値と、その個数
- 2番目に大きい値と、その個数（なければ、値 −1、個数 0）

2つの区間を合わせるときは、4つの (値, 個数) から、上位の2種類を選びます。

- 1番大きい値が同じ：個数を足す。2番目は、両方の2番目の大きい方（同じなら個数を足す）
- 違う：大きい方が1番。2番目は、「大きい方の2番目」と「小さい方の1番目」の大きい方（同じなら個数を足す）

どちらも O(1) なので、1回の操作は O(log N) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 4
3 3 1 4 5
2 1 3
2 5 5
1 3 3
2 2 4
```

出力
```text
1
0
2
```

最後は 3, 3, 4 で、2番目は 3 が2個です。

## コード

```python
import sys


def merge(p, q):  # (1 番の値, 個数, 2 番の値, 個数)
    a, ca, b, cb = p
    c, cc, d, cd = q
    if a == c:
        if b == d:
            return (a, ca + cc, b, cb + cd)
        return (a, ca + cc, b, cb) if b > d else (a, ca + cc, d, cd)
    if a < c:
        a, ca, b, cb, c, cc = c, cc, d, cd, a, ca
    # a が一番大きい。2 番目は b か c
    if b == c:
        return (a, ca, b, cb + cc)
    return (a, ca, b, cb) if b > c else (a, ca, c, cc)


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    size = 1
    while size < N:
        size *= 2
    empty = (-1, 0, -1, 0)
    tree = [empty] * (2 * size)
    for i in range(N):
        tree[size + i] = (data[2 + i], 1, -1, 0)
    for i in range(size - 1, 0, -1):
        tree[i] = merge(tree[2 * i], tree[2 * i + 1])
    out = []
    for q in range(2 + N, 2 + N + 3 * Q, 3):
        t, l, r = data[q:q + 3]
        if t == 1:
            i = l - 1 + size
            tree[i] = (r, 1, -1, 0)
            i >>= 1
            while i:
                tree[i] = merge(tree[2 * i], tree[2 * i + 1])
                i >>= 1
        else:
            l += size - 1
            r += size
            result = empty
            while l < r:
                if l & 1:
                    result = merge(result, tree[l])
                    l += 1
                if r & 1:
                    r -= 1
                    result = merge(result, tree[r])
                l >>= 1
                r >>= 1
            out.append(result[3])
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 「2番目」は値の種類で数えます。5, 5, 3 の2番目は 3 です。

## 覚えておきたいこと

「上位いくつかの値と個数」は、**2つの区間から合わせられる**ので、セグメント木に乗せられる。
