# ABC423 E - Sum of Subarrays

[問題ページ](https://atcoder.jp/contests/abc423/tasks/abc423_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数ごとに、何回足されるかを数える**

## 問題の要約

数列 A と質問 (L, R) があります。L〜R の中の、全部の連続する部分の合計を、全部足した値を答えてください。

- N, Q ≤ 3×10^5

## 考え方

A_j が何回足されるかを数えます。A_j を含む部分は、左はしが L〜j の `j − L + 1` 通り、右はしが j〜R の `R − j + 1` 通りなので、

```
Σ_{j = L}^{R} A_j (j − L + 1)(R − j + 1)
```

これを j について開くと、

```
(j − L + 1)(R − j + 1) = −j² + (L + R) j − (L − 1)(R + 1)
```

だから、`A_j`、`j A_j`、`j² A_j` の3つの**累積和**を作っておけば、質問1つを O(1) で答えられます。

## 小さい例で確認

入力
```text
3 2
1 2 3
1 2
1 3
```

出力
```text
6
20
```

1 つ目は 1 + 2 + (1 + 2) = 6 です。

## コード

```python
import sys
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = [0] + data[2:2 + N]
    s0 = list(accumulate(A))
    s1 = list(accumulate([j * a for j, a in enumerate(A)]))
    s2 = list(accumulate([j * j * a for j, a in enumerate(A)]))
    out = []
    for i in range(2 + N, 2 + N + 2 * Q, 2):
        l, r = data[i], data[i + 1]
        x = s0[r] - s0[l - 1]
        y = s1[r] - s1[l - 1]
        z = s2[r] - s2[l - 1]
        out.append(-z + (l + r) * y - (l - 1) * (r + 1) * x)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 部分ごとに足すと、質問1つで N² 回以上になります。

## 覚えておきたいこと

「全部の部分の合計」は、**1つの数が何回足されるか**。式を開いて、累積和を何本か用意する。
