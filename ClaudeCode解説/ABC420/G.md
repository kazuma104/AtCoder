# ABC420 G - sqrt(n²+n+X)

[問題ページ](https://atcoder.jp/contests/abc420/tasks/abc420_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2乗の差を、掛け算に直す**

## 問題の要約

`√(n² + n + X)` が整数になる整数 n を、全部求めてください。

- −10^14 ≤ X ≤ 10^14

## 考え方

`n² + n + X = m²`（m ≥ 0）とします。両辺を4倍して、2乗の形にまとめると、

```
(2n + 1)² + 4X − 1 = (2m)²
(2m − 2n − 1)(2m + 2n + 1) = 4X − 1
```

左の2つの数を d, e とすると、`d × e = 4X − 1` です。だから、`4X − 1` の**約数**を全部調べればよいです。

d, e から、`2n + 1 = (e − d) ÷ 2` なので、`n = ( (e − d)/2 − 1 ) / 2` です。4X − 1 は「4 で割ると 3 余る」奇数なので、d と e の一方は 4 で割って 1 余り、もう一方は 3 余ります。だから、n はいつも整数になります。

m がプラスかマイナスかは、d と e の符号を両方逆にして入れかえるのと同じで、n は変わりません。そこで、プラスとマイナスの約数を全部試し、n の重なりを除きます。

`|4X − 1| ≤ 4×10^14` なので、その平方根の 2×10^7 までの奇数を、numpy でまとめて調べます。

## 小さい例で確認

入力
```text
3
```

出力
```text
2
-3 2
```

n = 2 のとき √9 = 3、n = −3 のとき √9 = 3 です（4X − 1 = 11）。

## コード

```python
from math import isqrt
import numpy as np

X = int(input())
D = 4 * X - 1
divisors = []
d = np.arange(1, isqrt(abs(D)) + 1, 2, dtype=np.int64)
if len(d) == 0:
    d = np.array([1], dtype=np.int64)
divisors = d[abs(D) % d == 0].tolist()
ans = set()
for d in divisors:
    for d in (d, -d):
        e = D // d
        for a, b in ((d, e), (e, d)):
            ans.add(((b - a) // 2 - 1) // 2)
ans = sorted(ans)
print(len(ans))
print(*ans)
```

計算量：O(√|X|)

## 間違えやすいところ

- n はマイナスでもよいです。

## 覚えておきたいこと

「2乗 + 決まった数 = 2乗」は、**2乗の差 = 積**にして、約数を調べる。
