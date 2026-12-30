# ABC318 Ex - Count Strong Test Cases

[問題ページ](https://atcoder.jp/contests/abc318/tasks/abc318_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：間違いの条件を、輪ごとの確率に直す**

## 問題の要約

`P` と `Q` を 1〜N の順列とし、頂点 i と P_i を重さ Q_i の辺で結びます。輪がなくなるように辺を消すときの、重さの合計の最小が正解です。Alice は辺を番号の小さい順に見て「輪に含まれるなら消し」、Bob は大きい順に同じことをします。**2人とも間違える** (P, Q) の個数を求めてください（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

P は順列なので、グラフはいくつかの輪に分かれます。正解は、「輪ごとに、一番軽い辺を消す」ことです。

- Alice は、輪ごとに**番号が一番小さい**辺を消す。どの輪でも、それが一番軽ければ正しい
- Bob は、輪ごとに**番号が一番大きい**辺を消す

### 包除原理

```
答え = 全部 − （Alice が正しい） − （Bob が正しい） + （両方正しい）
```

### Alice が正しい個数

長さ k の輪で、決まった1本が一番軽い確率は `1/k` です。輪ごとの条件は、おたがいに関係しません（重さの大小の順番だけの話だから）。

順列を輪に分けて数えるときは、「長さ k の輪が `x^k ÷ k`」とした式の exp を使います。確率 `1/k` を掛けると、

```
（Alice が正しい個数） = (N!)² × [x^N] exp( Σ_k x^k ÷ k² )
```

Bob も、対称なので同じ個数です。

### 両方正しい個数

長さ2以上の輪では、番号が最小の辺と最大の辺が違うので、両方が一番軽いことはありえません。だから、全部の輪が長さ1、つまり P は「そのまま」だけで、Q は自由なので `N!` 個です。

exp は、多項式の逆数と対数を使って、ニュートン法で求めます。

## 小さい例で確認

入力
```text
2
```

出力
```text
0
```

2人のうち少なくとも1人は、必ず正しくなります。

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


N = int(input())
n = N + 1
inv = [0, 1] + [0] * N
for i in range(2, n):
    inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
inv = np.array(inv[:n], dtype=np.int64)


def inverse(f, n):  # 1 / f
    g = np.array([pow(int(f[0]), MOD - 2, MOD)], dtype=np.int64)
    while len(g) < n:
        m = min(2 * len(g), n)
        h = -convolve(f[:m], g)[:m] % MOD
        h[0] = (h[0] + 2) % MOD
        g = convolve(g, h)[:m]
    return g


def log(f, n):  # log f = ∫ f' / f
    d = f[1:] * np.arange(1, len(f)) % MOD
    h = convolve(d, inverse(f, n))[:n - 1]
    return np.concatenate([[0], h * inv[1:n] % MOD])


def exp(f):
    g = np.array([1], dtype=np.int64)
    while len(g) < len(f):
        m = min(2 * len(g), len(f))
        padded = np.concatenate([g, np.zeros(m - len(g), dtype=np.int64)])
        h = (f[:m] - log(padded, m)) % MOD
        h[0] = (h[0] + 1) % MOD
        g = convolve(g, h)[:m]
    return g


fact = 1
for i in range(1, n):
    fact = fact * i % MOD
right = int(exp(inv * inv % MOD)[N])
print((fact * fact * (1 - 2 * right) + fact) % MOD)
```

計算量：O(N log N)

## 間違えやすいところ

- 長さ1の輪（自分自身への辺）も輪なので、消さなければなりません。

## 覚えておきたいこと

順列の「輪ごとの条件」は、**exp の中の `x^k / k` に、輪1つの確率を掛ける**。
