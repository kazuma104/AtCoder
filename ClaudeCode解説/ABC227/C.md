# ABC227 C - ABC conjecture

[問題ページ](https://atcoder.jp/contests/abc227/tasks/abc227_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい2つを決める**

## 問題の要約

A ≤ B ≤ C で、A×B×C ≤ N となる正の整数の組は何個ですか。

- N ≤ 10^11

## 考え方

A と B を決めれば、C は `B 以上、N ÷ (A×B) 以下`なので、個数は `N ÷ (AB) − B + 1` 個とすぐに分かります。

- A は `A³ ≤ N` まで（約4600）
- B は `A × B² ≤ N` まで

組は全部で約3000万個です。B については numpy でまとめて計算すれば、すぐ終わります。

## 小さい例で確認

入力
```text
4
```

出力
```text
5
```

(1,1,1), (1,1,2), (1,1,3), (1,1,4), (1,2,2) です。

## コード

```python
import numpy as np
from math import isqrt

N = int(input())
count = 0
A = 1
while A**3 <= N:
    rest = N // A
    B = np.arange(A, isqrt(rest) + 1, dtype=np.int64)
    count += int((rest // B - B + 1).sum())
    A += 1
print(count)
```

計算量：O(N^(2/3))

## 間違えやすいところ

- `N ÷ A ÷ B` の切り捨てを続けて行っても、`N ÷ (AB)` の切り捨てと同じ値になります。

## 覚えておきたいこと

3つの数の積の問題は、**小さい2つを決めて、残りの範囲を計算**。
