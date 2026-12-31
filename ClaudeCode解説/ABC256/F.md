# ABC256 F - Cumulative Cumulative Cumulative Sum

[問題ページ](https://atcoder.jp/contests/abc256/tasks/abc256_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：式を展開して、3つのBITに分ける**

## 問題の要約

数列 A の累積和を B、B の累積和を C、C の累積和を D とします。「A_x を v にする」「D_x を答える」を Q 回行います（998244353 で割った余り）。

- N, Q ≤ 2×10^5

## 考え方

A_i が D_x に何回足されるかを考えると、`(x − i + 1)(x − i + 2) ÷ 2` 回です（3回累積和をとったとき）。

```
D_x = Σ_{i ≤ x} A_i × (x − i + 1)(x − i + 2) ÷ 2
```

このままだと x と i が混ざっているので、i について展開します。

```
(x − i + 1)(x − i + 2) = (x+1)(x+2) − (2x+3) × i + i²
```

だから、`A_i`、`i × A_i`、`i² × A_i` の3つの累積和があれば計算できます。1か所の変更と累積和は **BIT** でできるので、BIT を3つ使います。

**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
3 3
1 2 3
2 3
1 2 0
2 3
```

出力
```text
15
9
```

1×6 + 2×3 + 3×1 = 15 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = [0] + data[2:2 + N]
    MOD = 998244353
    bit0 = [0] * (N + 1)  # A_i
    bit1 = [0] * (N + 1)  # i × A_i
    bit2 = [0] * (N + 1)  # i² × A_i

    def add(i, a):
        p, q, r = a, a * i % MOD, a * i % MOD * i % MOD
        while i <= N:
            bit0[i] += p
            bit1[i] += q
            bit2[i] += r
            i += i & -i

    for i in range(1, N + 1):
        add(i, A[i])
    half = (MOD + 1) // 2
    pos = 2 + N
    out = []
    for _ in range(Q):
        if data[pos] == 1:
            x, v = data[pos + 1], data[pos + 2]
            pos += 3
            add(x, v - A[x])
            A[x] = v
        else:
            x = data[pos + 1]
            pos += 2
            p = q = r = 0
            i = x
            while i > 0:
                p += bit0[i]
                q += bit1[i]
                r += bit2[i]
                i -= i & -i
            total = (x + 1) * (x + 2) * (p % MOD) - (2 * x + 3) * (q % MOD) + r
            out.append(total % MOD * half % MOD)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 変更のときは、新しい値ではなく**差** `v − A_x` を足します。

## 覚えておきたいこと

x と i が混ざった式は、**展開して i だけの部分**に分け、それぞれ BIT で持つ。
