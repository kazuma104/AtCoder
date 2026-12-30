# ABC253 D - FizzBuzz Sum Hard

[問題ページ](https://atcoder.jp/contests/abc253/tasks/abc253_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全体から倍数を引いて、重なりを足す**

## 問題の要約

1〜N の整数のうち、A の倍数でも B の倍数でもないものの合計を求めてください。

- N, A, B ≤ 10^9

## 考え方

**包除原理**を使います。

```
全部の合計 − (A の倍数の合計) − (B の倍数の合計) + (A と B の最小公倍数の倍数の合計)
```

d の倍数の合計は、個数を `k = N ÷ d` とすると `d × (1 + 2 + … + k) = d × k(k+1) ÷ 2` です。

## 小さい例で確認

入力
```text
10 3 5
```

出力
```text
22
```

55 − 18 − 15 + 0 = 22 です。

## コード

```python
from math import gcd

N, A, B = map(int, input().split())


def total(d):  # d の倍数の合計
    k = N // d
    return d * k * (k + 1) // 2


print(total(1) - total(A) - total(B) + total(A * B // gcd(A, B)))
```

計算量：O(log N)

## 間違えやすいところ

- 両方の倍数は A×B の倍数とは限りません。**最小公倍数**を使います。

## 覚えておきたいこと

「どちらでもない」は、**全体から引いて、引きすぎた分を足す**。
