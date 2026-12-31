# ABC345 G - Sugoroku 5

[問題ページ](https://atcoder.jp/contests/abc345/tasks/abc345_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：多項式の累乗の、決まった次数の係数を全部求める**

## 問題の要約

マス 0 から始めて、1〜K の目が同じ確率で出るサイコロを振って進みます（N をこえる分は N に止まる）。ちょうど i 回で N に着く確率を、i = 1〜N の全部について求めてください（mod 998244353）。

- N ≤ 2×10^5

## 考え方

### 余事象

`q_i` = 「i 回振っても、まだ N に着いていない確率」とすると、答えは `q_{i−1} − q_i` です。

q_i は、「i 個の目の合計が N − 1 以下」になる確率です。`f(x) = x + x² + … + x^K` とすると、そのような目の出方の数は、`f(x)^i ÷ (1 − x)` の `x^{N−1}` の係数です（1 − x で割ると、係数が累積和になる）。

### 全部の i をまとめて求める

累乗の回数を、新しい変数 y で表すと、

```
1/(1 − x) ÷ (1 − y f(x)) = Σ_i y^i f(x)^i ÷ (1 − x)
```

です。左の分数の `x^{N−1}` の係数（y の多項式になる）が、全部の i の答えです。

### x の次数を半分にする

分数 `P(x) ÷ Q(x)` の `x^m` の係数を求めたいとき、分母と分子の両方に `Q(−x)` を掛けます。すると、分母 `Q(x) Q(−x)` は x の偶数乗だけになります。

だから、分子も、m と偶奇が同じところだけを残せばよく、`x²` を新しい x と見れば、**m が半分**になります。

1回ごとに、x の次数は半分、y の次数は2倍になるので、表の大きさは約 N のままです。約18回繰り返すと m = 0 になり、分子が答えになります。

x と y の表の掛け算は、1列に並べて（y の幅に余裕をもたせて）、FFT で計算します。

## 小さい例で確認

入力
```text
3 2
```

出力
```text
0
249561089
748683265
```

2回で着く確率は 3/4、3回で着く確率は 1/4 です。

## コード

```python
import numpy as np

MOD = 998244353


def fast_size(n):  # n 以上で、2, 3, 5 だけでできた数
    best = 1 << n.bit_length()
    five = 1
    while five < best:
        x = five
        while x < best:
            y = x
            while y < n:
                y *= 2
            best = min(best, y)
            x *= 3
        five *= 5
    return best


def split(f, size):  # 15 ビットずつに分けて FFT
    return np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)


def multiply(F, G, size, n):
    a = np.rint(np.fft.irfft(F[0] * G[0], size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(F[0] * G[1] + F[1] * G[0], size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(F[1] * G[1], size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def main():
    N, K = map(int, input().split())
    m = N - 1
    k = 1
    P = np.ones((m + 1, 1), dtype=np.int64)  # [x の次数][y の次数]
    Q = np.zeros((m + 1, 2), dtype=np.int64)  # 1 - y f(x)
    Q[0, 0] = 1
    Q[1:K + 1, 1] = MOD - 1
    while m > 0:
        width = 2 * k + 1  # 掛けた後の y の次数は 2k 以下
        P1 = np.zeros((m + 1, width), dtype=np.int64)
        Q1 = np.zeros((m + 1, width), dtype=np.int64)
        P1[:, :k] = P
        Q1[:, :k + 1] = Q
        R = Q1.copy()  # Q(-x)
        R[1::2] = (MOD - R[1::2]) % MOD
        size = fast_size((2 * m + 1) * width)
        n = (m + 1) * width
        FP, FQ, FR = split(P1.ravel(), size), split(Q1.ravel(), size), split(R.ravel(), size)
        P = multiply(FP, FR, size, n).reshape(m + 1, width)[m % 2::2, :2 * k]
        Q = multiply(FQ, FR, size, n).reshape(m + 1, width)[::2]
        m //= 2
        k *= 2
    ways = P[0].tolist() + [0]
    inv = pow(K, MOD - 2, MOD)
    power = 1
    before = 1  # q_0
    out = []
    for i in range(1, N + 1):
        power = power * inv % MOD
        now = ways[i] * power % MOD if i < N else 0
        out.append((before - now) % MOD)
        before = now
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- 「N をこえたら N に止まる」ので、最後の目は N − x 以上なら何でもよいです。余事象にすると、これを考えずに済みます。

## 覚えておきたいこと

「累乗の、決まった次数の係数を全部の i で」は、**Q(−x) を掛けて x の次数を半分に**していく（Power Projection）。
