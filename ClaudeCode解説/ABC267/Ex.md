# ABC267 Ex - Odd Sum

[問題ページ](https://atcoder.jp/contests/abc267/tasks/abc267_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：偶数個と奇数個を、±1で分ける**

## 問題の要約

A から**奇数個**を選んで、合計が M になる選び方は何通りですか（998244353 で割った余り）。

- N ≤ 10^5、M ≤ 10^6、A_i ≤ 10

## 考え方

A_i を選ぶことを「x^{A_i} を掛ける」と考えると、選び方の数は `Π (1 + x^{A_i})` の x^M の係数です。

### 奇数個だけを取り出す

選ぶたびに符号を反対にした式 `Π (1 − x^{A_i})` では、奇数個の選び方がマイナス、偶数個がプラスになります。だから、

```
奇数個 = (Π (1 + x^{A_i}) の係数 − Π (1 − x^{A_i}) の係数) ÷ 2
```

### 掛け算をまとめる

A_i は 1〜10 しかないので、値 v が c 個あれば `(1 ± x^v)^c` です。これは**二項定理**で、`x^{vk}` の係数が `(±1)^k C(c, k)` とすぐに分かります。

後は、10個の多項式を **FFT** で掛けます。小さいものから掛け、最後の1回は、x^M の係数だけを直接計算します。

## 小さい例で確認

入力
```text
4 5
1 2 2 5
```

出力
```text
2
```

{5} と {1,2,2} です。

## コード

```python
import numpy as np

MOD = 998244353
N, M = map(int, input().split())
A = list(map(int, input().split()))

fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
fact = np.array(fact, dtype=np.int64)
inv = np.array(inv, dtype=np.int64)


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << max(1, (n - 1).bit_length())
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def coefficient(sign):  # Π (1 + sign × x^(A_i)) の x^M の係数
    polys = [np.ones(1, dtype=np.int64)] * 2
    for v in range(1, 11):
        c = A.count(v)
        if c:
            k = np.arange(c + 1)
            binomial = fact[c] * inv[:c + 1] % MOD * inv[c::-1] % MOD
            if sign < 0:
                binomial[1::2] = -binomial[1::2] % MOD
            f = np.zeros(v * c + 1, dtype=np.int64)
            f[v * k] = binomial
            polys.append(f)
    while len(polys) > 2:  # 短いものから掛ける
        polys.sort(key=len)
        polys = polys[2:] + [convolve(polys[0], polys[1])]
    f, g = polys
    low, high = max(0, M - len(g) + 1), min(M, len(f) - 1)
    if low > high:
        return 0
    i = np.arange(low, high + 1)
    return int((f[i] * g[M - i] % MOD).sum() % MOD)


print((coefficient(1) - coefficient(-1)) * pow(2, MOD - 2, MOD) % MOD)
```

計算量：O(S log S)（S = A の合計）

## 間違えやすいところ

- 何も選ばない（0個）は偶数個なので、入りません。

## 覚えておきたいこと

「奇数個だけ」は、**符号を付けた式との差を半分**にすると取り出せる。
