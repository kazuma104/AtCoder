# ABC330 C - Minimize Abs 2

[問題ページ](https://atcoder.jp/contests/abc330/tasks/abc330_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：x を決めれば、y はほぼ決まる**

## 問題の要約

正の整数 D が与えられます。0 以上の整数 x, y についての `|x² + y² − D|` の最小値を求めてください。

- D ≤ 2×10^12

## 考え方

x を 0 から順に全部試します。`x² > D` となる x は、最初の1つだけ見れば十分なので、x は約141万以下です。

x を決めると、y² を `D − x²` に一番近づければよいです。`D − x²` の平方根を切り捨てた整数を r とすると、候補は **y = r と y = r + 1** の2つだけです。

平方根は、`math.isqrt` で正確に計算します。

## 小さい例で確認

入力
```text
21
```

出力
```text
1
```

x = 4, y = 2 で 20 です。

## コード

```python
from math import isqrt

D = int(input())
best = D
for x in range(isqrt(D) + 1):
    rest = D - x * x
    y = isqrt(rest)
    a = rest - y * y  # y
    b = (y + 1) * (y + 1) - rest  # y + 1
    if a < best:
        best = a
    if b < best:
        best = b
print(best)
```

計算量：O(√D)

## 間違えやすいところ

- 小数の平方根 `D ** 0.5` は、大きい数で1ずれることがあります。`isqrt` を使います。

## 覚えておきたいこと

変数が2つなら、**1つを全部試して、もう1つを計算で**求める。
