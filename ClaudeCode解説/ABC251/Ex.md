# ABC251 Ex - Fill Triangle

[問題ページ](https://atcoder.jp/contests/abc251/tasks/abc251_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二項係数を7で割った余りの累積和**

## 問題の要約

三角形のブロックの一番下の段 A（長さ N）が、連長圧縮（値と個数の M 組）で与えられます。上の段は、すぐ下の2つの和を 7 で割った余りです。上から K 段目を求めてください。

- N ≤ 10^9、M ≤ 200、K ≤ 5×10^5

## 考え方

### 二項係数

n = N − K 段上がるので、パスカルの三角形と同じように、

```
B_j = Σ_t C(n, t) × A_{j+t}   （7 で割った余り）
```

### 累積和でまとめる

`F(x) = C(n,0) + C(n,1) + … + C(n,x−1)` とします。A は同じ値が続くので、値の変わり目 e_1, e_2, …（最大 199 か所）だけを使って、

```
B_j = Σ_m (a_m − a_{m+1}) × F(e_m − j) + (最後の a) × 2^n
```

と書けます。変わり目ごとに、続いた K 個分の F が必要です。

### C(n, t) を 7 で割った余り

**リュカの定理**：7進法の桁ごとの二項係数の積になります。下6桁分（`7^6` = 117649 個）の表を作っておくと、表に「上の桁の値」を掛けるだけで、続いた範囲の C(n, t) がまとめて求まります。

その累積和に、範囲の始まりの F の値（これも桁ごとに計算できる）を足せば F になります。計算は 200 × 50万 = 1億で、numpy なら間に合います。

## 小さい例で確認

入力
```text
3 2 1
1 2
3 1
```

出力
```text
6
```

1 1 3 → 2 4 → 6 です。

## コード

```python
import sys
import numpy as np
from math import comb


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M, K = data[:3]
    a = data[3::2]
    c = data[4::2]
    n = N - K
    B = 7**6
    small = [[comb(i, j) % 7 for j in range(7)] for i in range(7)]

    def binom(p, t):  # C(p, t) を 7 で割った余り
        result = 1
        while t > 0 or p > 0:
            result = result * small[p % 7][t % 7] % 7
            p //= 7
            t //= 7
        return result

    def prefix(p, x):  # C(p,0) + ... + C(p,x-1) を 7 で割った余り
        if x <= 0:
            return 0
        if p == 0:
            return 1
        low = sum(small[p % 7][:x % 7])
        return (prefix(p // 7, x // 7) * pow(2, p % 7, 7) + binom(p // 7, x // 7) * low) % 7

    # C(n の下 6 桁, t) の表
    table = np.array([1], dtype=np.int64)
    rest = n
    for _ in range(6):
        digit = np.array(small[rest % 7], dtype=np.int64)
        table = np.outer(digit, table).ravel() % 7
        rest //= 7
    multiples = [(table * k % 7).astype(np.int32) for k in range(7)]

    answer = np.zeros(K, dtype=np.int64)
    end = 0
    for m in range(M - 1):
        end += c[m]
        k = (a[m] - a[m + 1]) % 7
        # x = end-K+1 〜 end の F(x) が必要（j = K-1 〜 0）
        start = end - K + 1
        F = np.zeros(K, dtype=np.int32)
        s = max(start, 0)
        if s <= end:
            # F(s), F(s+1), ... : 最初の値に C(n,s), C(n,s+1), ... を足していく
            values = np.empty(end - s + 1, dtype=np.int32)
            values[0] = prefix(n, s)
            t = s
            while t < end:
                block, low = divmod(t, B)
                length = min(B - low, end - t)
                part = multiples[binom(n // B, block)][low:low + length]
                values[t - s + 1:t - s + 1 + length] = part
                t += length
            F[s - start:] = np.cumsum(values, dtype=np.int32) % 7
        answer += k * F[::-1]
    answer = (answer + a[-1] * pow(2, n, 7)) % 7
    print(*answer.tolist())


main()
```

計算量：O(MK)

## 間違えやすいところ

- 1段ずつ計算すると、N が 10^9 なので終わりません。

## 覚えておきたいこと

小さい素数で割った二項係数は、**リュカの定理**で桁ごとに計算できる。
