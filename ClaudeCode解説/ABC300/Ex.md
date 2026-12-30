# ABC300 Ex - Fibonacci: Revisited

[問題ページ](https://atcoder.jp/contests/abc300/tasks/abc300_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：偶数番目と奇数番目に分けながら、半分にしていく**

## 問題の要約

`a_0 = … = a_{K−1} = 1`、その後は「直前の K 個の合計」で決まる数列があります。N のビットの一部だけを使った数 m（`m AND N = m`）の全部について、a_m の合計を求めてください（998244353 で割った余り）。

- K ≤ 5×10^4、N ≤ 10^18

## 考え方

### 分数の形で表す

数列を多項式 `a_0 + a_1 x + a_2 x² + …` で表すと、漸化式から、

```
P(x) ÷ Q(x)、  Q(x) = 1 − x − x² − … − x^K
```

という分数の形になります。

### 半分にする

分母と分子に `Q(−x)` を掛けると、分母 `Q(x) Q(−x)` は**偶数次の項だけ**になります。分子を偶数次 `E(x²)` と奇数次 `x × O(x²)` に分けると、

- 偶数番目の a を並べた列：`E(x) ÷ Q'(x)`
- 奇数番目の a を並べた列：`O(x) ÷ Q'(x)`

（Q' は、分母の x² を x に置きかえたもの）です。つまり、番号が半分の、同じ形の問題になります（**Bostan–Mori 法**）。

### N のビットを下から見る

- N の一番下のビットが 0：m も偶数だけなので、分子を `E` にする
- 1：m は偶数でも奇数でもよいので、両方を足して、分子を `E + O` にする

これで、N のビットを1つ減らせます。約60回繰り返して N = 0 になったら、答えは `P(0) ÷ Q(0)` です。

多項式の次数はずっと K 以下のままなので、1回が FFT 数回分で済みます。

## 小さい例で確認

入力
```text
2 6
```

出力
```text
21
```

m = 0, 2, 4, 6 で 1 + 2 + 5 + 13 です。

## コード

```python
import numpy as np

MOD = 998244353
K, N = map(int, input().split())
n = 2 * K + 1
size = 1 << (n - 1).bit_length()
size = max(size, 2)

P = (1 - np.arange(K + 1, dtype=np.int64)) % MOD
P[K] = 0
Q = np.full(K + 1, MOD - 1, dtype=np.int64)
Q[0] = 1
while N > 0:
    R = Q.copy()  # Q(-x)
    R[1::2] = -R[1::2] % MOD
    both = np.stack([P, Q])
    # both に R を掛ける（15 ビットずつに分けて FFT）
    f1, f2 = np.fft.rfft(both >> 15, size), np.fft.rfft(both & 32767, size)
    g1, g2 = np.fft.rfft(R >> 15, size), np.fft.rfft(R & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:, :n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:, :n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:, :n]).astype(np.int64) % MOD
    up, down = (((a << 15) + b) % MOD * 32768 + c) % MOD
    P = up[0::2].copy()
    if N & 1:
        P[:K] += up[1::2]
        P %= MOD
    Q = down[0::2]
    N >>= 1
print(int(P[0]) * pow(int(Q[0]), MOD - 2, MOD) % MOD)
```

計算量：O(K log K log N)

## 間違えやすいところ

- m = 0 も条件を満たすので、a_0 = 1 も足します。

## 覚えておきたいこと

漸化式の遠くの項は、**分数の形にして Q(−x) を掛け、半分ずつ**にする。
