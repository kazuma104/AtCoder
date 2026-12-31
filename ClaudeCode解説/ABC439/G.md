# ABC439 G - Sugoroku 6

[問題ページ](https://atcoder.jp/contests/abc439/tasks/abc439_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：べき乗の係数をまとめて求め、分数の和にする**

## 問題の要約

マス 0〜N のすごろくを L 人でします。サイコロは A_1, …, A_M が同じ確率で出ます。1番の人から順に振り、最初にマス N に着いた人の勝ちです。人 i が勝つ確率を、998244353 で割った余りの形で、全部の i について求めてください。

- N, L ≤ 2.5×10^5

## 考え方

とてもむずかしい問題です。大きく2段階に分けます。

### 式にする

`f[t]` = 1人が t 回振っても、まだ N に着いていない確率、とします。人 i が t 回目に勝つのは、

- 人 i がちょうど t 回目に着く：`f[t − 1] − f[t]`
- 前の i − 1 人は、t 回振ってもまだ着いていない：`f[t]^{i − 1}`
- 後の L − i 人は、t − 1 回振ってもまだ着いていない：`f[t − 1]^{L − i}`

なので、`a = f[t]`、`b = f[t − 1]` として、

```
答え_i = Σ_t (b − a) × a^{i−1} × b^{L−i}
```

### 1. f を全部求める

サイコロ1回を表す多項式を `A(x) = Σ x^{A_j} ÷ M` とすると、`f[t]` は `A(x)^t` の N − 1 次以下の係数の合計、つまり `A(x)^t ÷ (1 − x)` の `x^{N−1}` の係数です。

全部の t をまとめて、`1 ÷ ((1 − x)(1 − y A(x)))` の `x^{N−1}` の係数を、y の多項式として求めます。分子と分母に「分母の x を −x に変えたもの」を掛けると、分母は x² だけの式になります。欲しい次数の、奇数の部分だけを取れば、**x の次数が半分**になります（y の次数は2倍）。これを log N 回くり返すと、x がなくなります（**べき射影**と呼ばれる方法です）。

### 2. 答えの式を計算する

i についての多項式にすると、`Σ_i a^{i−1} b^{L−i} y^{i−1}` は、`y^{L−1}` 次までは `b^L ÷ (b − a y)` と同じです。だから、答えは

```
Σ_t (b − a) b^L ÷ (b − a y)
```

の係数です。分数の和を、2つずつ通分していき（トーナメントのように）、最後に「分子 ÷ 分母」を**逆数の多項式**で計算します。

どちらも、FFT を使って O(N log² N) です。

## 小さい例で確認

入力
```text
2 2 2
1 2
```

出力
```text
249561089
748683265
```

人 1 が勝つ確率は 1/2 + (1/2)² = 3/4 です。1 回目に 2 が出るか、2 人とも 1 回目に 1 が出たときに勝ちます。

## コード

```python
import sys
import numpy as np

MOD = 998244353
fft, ifft = np.fft.fft, np.fft.ifft
rfft, irfft = np.fft.rfft, np.fft.irfft


def join(high, mid, low):  # 15 ビットずつに分けた結果を合わせる
    high = np.rint(high).astype(np.int64) % MOD
    mid = np.rint(mid).astype(np.int64) % MOD
    low = np.rint(low).astype(np.int64)
    return (((high << 15) + mid) % MOD * (1 << 15) + low) % MOD


def convolve(f, g):
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length()
    f1, f2 = rfft(f >> 15, size), rfft(f & 32767, size)
    g1, g2 = rfft(g >> 15, size), rfft(g & 32767, size)
    return join(irfft(f1 * g1, size), irfft(f1 * g2 + f2 * g1, size), irfft(f2 * g2, size))[:n]


def inverse(f, n):  # f × g = 1 となる g を n 項まで
    g = np.array([pow(int(f[0]), -1, MOD)], dtype=np.int64)
    k = 1
    while k < n:
        k *= 2
        h = -convolve(convolve(g, g), f[:k])[:k]
        h[:k // 2] += 2 * g
        g = h % MOD
    return g[:n]


def survive(N, A, M):  # f[0], f[1], ... を求める
    n = 1 << (N - 1).bit_length()
    # 分子は P、分母は 1 + y Q。x^(n-1) の係数が答えになるように、分子をずらす
    P = np.zeros((n, 1), dtype=np.int64)
    P[n - N:] = 1
    Q = np.zeros((n, 1), dtype=np.int64)
    Q[A[A < n]] = MOD - pow(M, -1, MOD)
    m = 1
    while n > 1:
        def spectrum(X):
            return fft(rfft(X, 2 * m, axis=1), 2 * n, axis=0)

        def back(X):
            return irfft(ifft(X, axis=0)[:n // 2], 2 * m, axis=1)

        p1, p2 = spectrum(P >> 15), spectrum(P & 32767)
        q1, q2 = spectrum(Q >> 15), spectrum(Q & 32767)
        half = np.exp(np.arange(n) * (1j * np.pi / n))[:, None] / 2

        def odd(X, Y):  # X(x) Y(-x) の奇数次の部分
            return (X[:n] * Y[n:] - X[n:] * Y[:n]) * half

        U = join(back(odd(p1, q1)), back(odd(p1, q2) + odd(p2, q1)), back(odd(p2, q2)))
        V = join(
            back(q1[:n] * q1[n:]),
            back(q1[:n] * q2[n:] + q2[:n] * q1[n:]),
            back(q2[:n] * q2[n:]),
        )
        new_P = np.zeros((n // 2, 2 * m), dtype=np.int64)
        new_P[:, 1:] = U[:, :-1]
        new_P[:, :m] += P[1::2]
        new_Q = np.zeros((n // 2, 2 * m), dtype=np.int64)
        new_Q[:, 1:] = V[:, :-1]
        new_Q[:, :m] += 2 * Q[::2]
        P, Q = new_P % MOD, new_Q % MOD
        n //= 2
        m *= 2
    return P[0]


def main():
    N, M, L = map(int, sys.stdin.readline().split())
    A = np.array(sys.stdin.readline().split(), dtype=np.int64)
    turns = (N - 1) // int(A[0]) + 1  # これだけ振れば、必ず着く
    f = np.zeros(turns + 1, dtype=np.int64)
    f[:turns] = survive(N, A, M)[:turns]
    a, b = f[1:], f[:turns]
    w = (b - a) % MOD * np.array([pow(x, L, MOD) for x in b.tolist()], dtype=np.int64) % MOD
    # 分数 w / (b - a y) を、2 つずつ通分して足す
    size = 1 << (turns - 1).bit_length()
    num = np.zeros((size, 1), dtype=np.int64)
    den = np.zeros((size, 2), dtype=np.int64)
    num[:turns, 0] = w
    den[:, 0] = 1
    den[:turns, 0] = b
    den[:turns, 1] = -a % MOD
    while size > 1:
        size //= 2
        p, q, r, s = num[::2], den[::2], num[1::2], den[1::2]
        k = num.shape[1]
        if k <= 16:  # 小さいうちは、そのまま掛ける
            num = np.zeros((size, 2 * k), dtype=np.int64)
            den = np.zeros((size, 2 * k + 1), dtype=np.int64)
            for i in range(k + 1):
                num[:, i:i + k] += p * s[:, i:i + 1] % MOD + r * q[:, i:i + 1] % MOD
                den[:, i:i + k + 1] += q * s[:, i:i + 1] % MOD
            num %= MOD
            den %= MOD
        else:
            z = 4 * k
            p1, p2, q1, q2, r1, r2, s1, s2 = [
                rfft(x, z) for t in (p, q, r, s) for x in (t >> 15, t & 32767)
            ]
            num = join(
                irfft(p1 * s1 + r1 * q1, z),
                irfft(p1 * s2 + p2 * s1 + r1 * q2 + r2 * q1, z),
                irfft(p2 * s2 + r2 * q2, z),
            )[:, :2 * k]
            den = join(irfft(q1 * s1, z), irfft(q1 * s2 + q2 * s1, z), irfft(q2 * s2, z))[:, :2 * k + 1]
    bottom = np.zeros(L, dtype=np.int64)
    bottom[:min(L, den.shape[1])] = den[0][:L]
    ans = convolve(num[0][:L], inverse(bottom, L))[:L]
    print("\n".join(map(str, ans.tolist())))


main()
```

計算量：O(N log² N + L log L)

## 間違えやすいところ

- 前の人と後の人で、振った回数が1回違います。
- まれに、確率を 998244353 で割った余りがちょうど 0 になる t があると、この方法の割り算が使えません（起こる可能性はとても低いです）。

## 覚えておきたいこと

「多項式の t 乗の、1つの係数」を全部の t で求めるには、**2変数の分数の、x の次数を半分にしていく**。分数の和は、トーナメントのように通分する。
