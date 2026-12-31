# ABC077 B - Around Square

[問題ページ](https://atcoder.jp/contests/abc077/tasks/abc077_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平方根を整数で求める**

## 問題の要約

N 以下の平方数（整数の 2 乗）のうち、最大のものを求めてください。

- N ≤ 10^9

## 考え方

`x × x ≤ N` となる最大の整数 x を求めます。10^9 の平方根は約 31623 なので、1 から順に試しても間に合います。

Python には、平方根の切り捨てを正確に求める `math.isqrt` があります。

## 小さい例で確認

入力
```text
10
```

出力
```text
9
```

3² = 9、4² = 16 です。

## コード

```python
from math import isqrt

N = int(input())
x = isqrt(N)
print(x * x)
```

計算量：O(1)

## 間違えやすいところ

- `int(N ** 0.5)` は小数の計算なので、大きい数では 1 ずれることがあります。

## 覚えておきたいこと

整数の平方根は `math.isqrt`。
