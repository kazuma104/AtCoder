# ABC281 Ex - Alchemy

[問題ページ](https://atcoder.jp/contests/abc281/tasks/abc281_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前の結果を使う多項式の積を、半分ずつ計算する**

## 問題の要約

レベル1の宝石が A 種類あります。レベル n の宝石は、「種類が全部違う、レベルが n 未満の宝石 n 個（レベル2以上は、同じレベルのものは1個まで）」から作れます。レベル N の宝石は何種類ありますか（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

レベル n の宝石の種類の数を `f_n` とします。使う宝石の選び方を多項式で表すと、

- レベル1：A 種類から好きなだけ → `(1 + x)^A`
- レベル i（2以上）：1個も使わないか、f_i 種類から1個 → `1 + f_i x`

なので、

```
f_n = [x^n]  (1 + x)^A × Π_{i=2}^{n−1} (1 + f_i x)
```

### 半分ずつ計算する

f_n を求めるのに、f_2〜f_{n−1} が必要です。そこで、**分割統治**をします。

区間 [l, r) の f を求める関数に、「l より前の全部を掛けた多項式 Q」の係数を渡します。区間の中で掛ける多項式の次数は小さいので、必要な係数は **x^l〜x^(r−1) だけ**です。

1. 前半 [l, m) を、Q の係数の前半を渡して求める
2. 前半の積 `Π (1 + f_i x)` を Q に掛け、x^m〜x^(r−1) の係数を取り出す
3. 後半 [m, r) を求める

長さが小さいときは、1つずつ直接計算します。

## 小さい例で確認

入力
```text
3 3
```

出力
```text
10
```

f_2 = C(3,2) = 3、f_3 = C(3,3) + 3 × C(3,2) = 1 + 9 = 10 です。

## コード

```python
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << max(1, (n - 1).bit_length())
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N, A = map(int, input().split())
f = [0] * (N + 2)
f[1] = A % MOD


def solve(l, r, Q):  # Q は x^l 〜 x^(r-1) の係数。Π (1 + f_i x) を返す
    n = r - l
    if n <= 64:
        Q = Q.copy()
        product = np.zeros(n + 1, dtype=np.int64)
        product[0] = 1
        for t in range(n):
            x = int(Q[t])
            f[l + t] = x
            Q[t + 1:] = (Q[t + 1:] + x * Q[t:-1]) % MOD
            product[1:] = (product[1:] + x * product[:-1]) % MOD
        return product
    m = (l + r) // 2
    left = solve(l, m, Q[:m - l])
    right = solve(m, r, convolve(Q, left)[m - l:n])
    return convolve(left, right)


if N >= 2:
    inv = [0, 1]
    for i in range(2, N + 1):
        inv.append(MOD - MOD // i * inv[MOD % i] % MOD)
    binomial = [1]  # C(A, k)
    for k in range(1, N + 1):
        binomial.append(binomial[-1] * (A - k + 1) % MOD * inv[k] % MOD)
    solve(2, N + 1, np.array(binomial[2:], dtype=np.int64))
print(f[N])
```

計算量：O(N log² N)

## 間違えやすいところ

- N = 1 のときの答えは A です。

## 覚えておきたいこと

「前の答えを使う畳み込み」は、**前半を求めてから、後半にまとめて効かせる**分割統治。
