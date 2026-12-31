# ABC479 G - Tuning

[問題ページ](https://atcoder.jp/contests/abc479/tasks/abc479_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：原点を通る直線に、全部の点を寄せる**

## 問題の要約

数列 A, B に、有理数の列 c, d を足して、全部の i, j で `(A_i + c_i)(B_j + d_j) = (A_j + c_j)(B_i + d_i)` となるようにします。`Σ(|c_i| + |d_i|)` の最小を、既約分数で求めてください。

- N ≤ 2×10^5

## 考え方

### 図で考える

点 `(A_i, B_i)` を動かして、全部を**原点を通る1本の直線**の上に乗せる問題です。

直線を `u x + v y = 0` とすると、点 (a, b) を、縦か横の片方だけに動かして乗せるのが一番安く、コストは

```
|u a + v b| ÷ max(|u|, |v|)
```

です。`max(|u|, |v|) = 1` としておけば、コストの合計は `Σ |u A_i + v B_i|` です。

### 2 つの場合

- u = 1、−1 ≤ v ≤ 1：`Σ |A_i + v B_i|`
- v = 1、−1 ≤ u ≤ 1：A と B を入れかえたもの

どちらも、v についての、下にふくらんだ折れ線です。傾きの折れる点は `v = −A_i ÷ B_i` で、折れる大きさは |B_i| に比例します。だから、最小になるのは、**重み |B_i| の中央値**の所です。範囲 [−1, 1] の外なら、はしの −1 か 1 になります。

### 分数の計算

最小の点を `v = x ÷ y` とすると、コストは `Σ |A_i y + x B_i| ÷ y` です。2 つの場合の小さい方を、約分して答えます。

## 小さい例で確認

入力
```text
2
1 2
2 1
```

出力
```text
3 2
```

(1, 2) を (1, 1/2) へ動かすと、2 点が1つの直線に乗り、3/2 です。両方を直線 y = x に乗せると 2 かかります。

## コード

```python
import sys
from fractions import Fraction
import numpy as np


def solve(A, B):  # Σ |A_i + v B_i| の最小（-1 <= v <= 1）
    sign = np.sign(B)
    use = sign != 0
    a, b = (-A * sign)[use], (B * sign)[use]  # 折れる点は a / b（b > 0）
    x, y = 0, 1
    if len(b):
        order = np.argsort(a / b)
        weight = np.cumsum(b[order])
        i = order[np.searchsorted(2 * weight, weight[-1])]  # 重みの中央値
        x, y = int(a[i]), int(b[i])
    if x > y:
        x, y = 1, 1
    elif x < -y:
        x, y = -1, 1
    return Fraction(int(np.abs(A * y + x * B).sum()), y)


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
A, B = data[1:N + 1], data[N + 1:]
ans = min(solve(A, B), solve(B, A))
print(ans.numerator, ans.denominator)
```

計算量：O(N log N)

## 間違えやすいところ

- B_i = 0 の点は、v を変えてもコストが変わらないので、中央値には入れません。

## 覚えておきたいこと

「比をそろえる」は、**原点を通る直線に乗せる**。`Σ|一次式|` の最小は、重み付きの中央値。
