# ABC315 Ex - Typical Convolution Problem

[問題ページ](https://atcoder.jp/contests/abc315/tasks/abc315_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前半から後半への影響を、まとめて計算する**

## 問題の要約

`F_0 = 1`、`F_n = A_n × Σ_{i+j<n} F_i F_j` で決まる数列の、F_1〜F_N を求めてください（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

`G_m = Σ_{i+j=m} F_i F_j`（F と F の畳み込み）とすると、`F_n = A_n × (G_0 + G_1 + … + G_{n−1})` です。

F が分からないと G が計算できず、G が分からないと次の F が計算できません。でも、F_n に必要なのは、n より小さい番号の F だけです。

### 分割統治（オンライン畳み込み）

区間 [l, r) を半分に分け、

1. 左半分 [l, m) の F を全部求める
2. 左半分の F から、右半分の G への影響を、**FFT でまとめて**足す
3. 右半分を求める

2 では、「左半分の F」と「番号が r − l より小さい F」を掛けます。`F_i F_j` と `F_j F_i` があるので、l > 0 のときは2倍します。l = 0 のときは、左半分同士を掛けます（2倍しない）。

区間が短くなったら、1つずつ直接計算します。全体で O(N log² N) です。

## 小さい例で確認

入力
```text
5
1 2 3 4 5
```

出力
```text
1 6 48 496 6240
```

F_1 = 1、F_2 = 2 × (1 + 2) = 6 です。

## コード

```python
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def main():
    N = int(input())
    A = [0] + list(map(int, input().split()))
    n = N + 1
    F = np.zeros(n, dtype=np.int64)
    G = np.zeros(n, dtype=np.int64)
    total = 0  # G_0 + ... + G_{n-1}

    def solve(l, r):
        nonlocal total
        if r - l <= 128:
            for i in range(l, r):
                x = A[i] * total % MOD if i > 0 else 1
                F[i] = x
                # F_i と、F_0 〜 F_{r-i-1} の積
                size = min(i, r - i) if l == 0 else r - i
                G[i:i + size] += 2 * x * F[:size] % MOD
                if l == 0 and 2 * i < r:
                    G[2 * i] += x * x % MOD
                total = (total + int(G[i])) % MOD
            return
        m = (l + r + 1) // 2  # 左を長めにして、いつも r - l <= l にする
        solve(l, m)
        if l == 0:
            h = convolve(F[:m], F[:m])[m:r]
            G[m:m + len(h)] += h
        else:
            h = convolve(F[l:m], F[:r - l])[m - l:r - l]
            G[m:r] += 2 * h
        G[m:r] %= MOD
        solve(m, r)

    solve(0, n)
    print(*F[1:].tolist())


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- l = 0 のときと l > 0 のときで、数え方（2倍するか）が違います。
- 右半分を長くすると、まだ求めていない F を使ってしまうことがあります。

## 覚えておきたいこと

「前の値の畳み込みで次が決まる」数列は、**分割統治 + FFT**（オンライン畳み込み）。
