# ABC400 G - Patisserie ABC 3

[問題ページ](https://atcoder.jp/contests/abc400/tasks/abc400_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：組にしないで、1個ずつ項目を選ぶ。値段を付けて個数を合わせる**

## 問題の要約

N 個のケーキに3つの値 X, Y, Z があります。ペアの価格は、3つの項目それぞれの和の、最大です。K 組のペアを作るときの、価格の合計の最大を求めてください（テストケースは T 個、N の合計は 10^5 以下）。

## 考え方

### 組を忘れる

ペアの価格は max なので、「ペアごとに、X, Y, Z のどれか1つの項目を選んで足す」と考えても、最大は同じです。すると、ケーキ1個ごとに、「使わない・X で使う・Y で使う・Z で使う」を選ぶだけになり、条件は、

- 使う個数が全部で 2K 個
- X で使う個数、Y で使う個数、Z で使う個数が、どれも**偶数**

です。

### 個数の条件をなくす

使う個数を状態にすると多すぎます。K 組のときの最大を w(K) とすると、w の増え方はだんだん小さくなります（ペアを選ぶ問題（マッチング）の性質）。そこで、使うケーキ1個ごとに**値段** μ/2 を引くことにして、個数は自由に選びます（**ラグランジュ緩和**、エイリアン DP とも呼ばれる）。

```
h(μ) = （個数が自由なときの最大） + K × μ
```

とすると、`w(K) = h(μ) の最小` です。h は下にふくらんだ関数なので、二分探索で最小を探します。μ は整数だけでよいです（w の増え方が整数のため）。半分が出ないように、全部の値を2倍して計算します。

個数が自由なら、覚えるのは3つの項目の個数の**偶奇**、8通りだけです。

**PyPy** で提出してください。大きい方を選ぶ計算がとても多く、`if` による枝分かれが多いと PyPy が遅くなるので、引き算だけで `max` を計算する関数 `larger` を使っています。

## 小さい例で確認

入力
```text
1
3 1
6 3 8
3 5 0
2 7 3
```

出力
```text
12
```

2番目と3番目を Y で組にして 12 です。

## コード

```python
import sys


LOW = -(1 << 60)


def larger(a, b):  # max(a, b) を、if を使わずに計算する
    d = a - b
    return a - (d & d >> 63)


def h(X, Y, Z, K, mu):
    # a = 全部偶数、b, c, d = X だけ・Y だけ・Z だけ奇数、
    # e, f, g = XY・XZ・YZ が奇数、k = 全部奇数
    a = 0
    b = c = d = e = f = g = k = LOW
    for i in range(len(X)):
        x, y, z = X[i] - mu, Y[i] - mu, Z[i] - mu
        a, b, c, d, e, f, g, k = (
            larger(larger(a, b + x), larger(c + y, d + z)),
            larger(larger(b, a + x), larger(e + y, f + z)),
            larger(larger(c, e + x), larger(a + y, g + z)),
            larger(larger(d, f + x), larger(g + y, a + z)),
            larger(larger(e, c + x), larger(b + y, k + z)),
            larger(larger(f, d + x), larger(k + y, b + z)),
            larger(larger(g, k + x), larger(d + y, c + z)),
            larger(larger(k, g + x), larger(f + y, e + z)),
        )
    return a + 2 * K * mu


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, K = data[p], data[p + 1]
        p += 2
        X = [2 * x for x in data[p:p + 3 * N:3]]
        Y = [2 * x for x in data[p + 1:p + 3 * N:3]]
        Z = [2 * x for x in data[p + 2:p + 3 * N:3]]
        p += 3 * N

        low, high = 0, 2 * 10**9 + 1  # h が増え始める場所を探す
        while low < high:
            m = (low + high) // 2
            if h(X, Y, Z, K, m) <= h(X, Y, Z, K, m + 1):
                high = m
            else:
                low = m + 1
        out.append(h(X, Y, Z, K, low) // 2)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N × 32 × log(値の最大))

## 間違えやすいところ

- 3つの値の最大だけを見て、大きい順に 2K 個選ぶと、同じ項目の個数が奇数になることがあります。

## 覚えておきたいこと

「ちょうど K 個」が難しいときは、**1個ごとに値段を付けて、個数を自由にする**。最大の max は、どれか1つを選ぶことに直す。
