# ABC411 E - E [max]

[問題ページ](https://atcoder.jp/contests/abc411/tasks/abc411_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値の小さい順に、確率の積を直していく**

## 問題の要約

N 個のさいころの面の数が与えられます。全部を振ったとき、出た目の最大の期待値を求めてください（998244353 で割った余り）。

- N ≤ 10^5

## 考え方

最大が x 以下になるのは、全部のさいころが x 以下のときです。さいころ i の、x 以下の面の個数を c_i とすると、

```
F(x) = Π c_i / 6
```

期待値は、`x × ( F(x) − F(1つ前の値) )` を全部の値について足したものです。

全部の面を**小さい順**に並べ、1面ずつ加えていきます。さいころ i の面が加わると、c_i が 1 増えるので、積を `(c_i + 1) / c_i` 倍します。

c_i = 0 のさいころがある間は、F は 0 です。0 で割れないので、「まだ 0 のさいころの個数」を別に数え、積には 0 でないものだけを入れます。

## 小さい例で確認

入力
```text
2
1 1 4 4 4 4
1 1 1 2 2 2
```

出力
```text
166374062
```

4 が出る確率は 2/3、そうでなければ、1 と 2 が半分ずつなので、8/3 + 1/2 = 19/6 です。

## コード

```python
import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    # (値, さいころの番号) を1つの整数にまとめて、速く並べる
    faces = sorted([a << 17 | i // 6 for i, a in enumerate(data[1:])])
    inverse = [0] + [pow(c, -1, MOD) for c in range(1, 7)]
    count = [0] * N
    zero = N
    product = pow(inverse[6], N, MOD)
    before = 0
    ans = 0
    for f in faces:
        a, i = f >> 17, f & (1 << 17) - 1
        c = count[i]
        if c == 0:
            zero -= 1
        else:
            product = product * (c + 1) % MOD * inverse[c] % MOD
        count[i] = c + 1
        if zero == 0:
            ans += a * (product - before)
            before = product
    print(ans % MOD)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ値が続くときも、1面ずつ「増えた分」を足せば、合計は同じです。

## 覚えておきたいこと

最大の期待値は、**「x 以下の確率」の差**で計算する。小さい順に加えて、積を直す。
