# ABC473 G - Wipeout

[問題ページ](https://atcoder.jp/contests/abc473/tasks/abc473_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：むだな操作の回数は、「記録の更新」の回数で決まる**

## 問題の要約

1〜N のカードが、ランダムな順に裏返しで並んでいます。1枚を表にし、書かれた数が x（最初は 1）なら食べて x を 1 増やし、違えば裏にもどします（数は覚えておける）。操作の回数の平均が最小になるように行動するとき、操作がちょうど K 回になる確率を、998244353 で割った余りの形で求めてください。

- N ≤ 5×10^5

## 考え方

### 最善の行動

x の場所を知っていれば、それを食べます。知らなければ、まだ見ていないカードを1枚めくります。

操作の回数は、`N + （めくったが、食べられなかった回数）` です。

### 食べられるのはいつか

まだ見ていないカードを、めくる順に並べると、ランダムな順列です。めくった数 v を、すぐに食べられるのは、x = v のとき、つまり、**v より小さい数を、もう全部見ている**ときです。

「数 v を見た順番」を t_v とすると、これは `t_v` が `t_1, …, t_{v−1}` のどれよりも大きいことです。つまり、列 t の「**最大の更新**」です。更新の回数を r とすると、

```
操作の回数 = N + (N − r) = 2N − r
```

### 個数

長さ N の順列で、最大の更新がちょうど r 回のものの個数は、

```
x (x + 1) (x + 2) … (x + N − 1)
```

の `x^r` の係数です（後ろから順位を決めると、i 番目が更新になるのは、i 通りのうち 1 通り）。r = 2N − K の係数を N! で割れば、答えです。

### 積を速く求める

`f_m(x) = x (x + 1) … (x + m − 1)` とすると、

```
f_{2m}(x) = f_m(x) × f_m(x + m)
```

`f_m(x + m)` は、二項定理で開くと、1回の**たたみ込み**で求まります。これで、m を2倍ずつ増やせます。最後の1回は、必要な係数が1つだけなので、掛け算を全部行わず、その係数だけを計算します。

## 小さい例で確認

入力
```text
2 3
```

出力
```text
499122177
```

(2, 1) の順にめくると、2 は食べられず 3 回かかります。確率は 1/2 です。

## コード

```python
import numpy as np

MOD = 998244353


def times(a, b):  # 多項式の積（15 ビットずつに分けて FFT）
    n = len(a) + len(b) - 1
    z = 1 << (n - 1).bit_length() if n > 1 else 2
    a1, a2 = np.fft.rfft(a >> 15, z), np.fft.rfft(a & 32767, z)
    b1, b2 = np.fft.rfft(b >> 15, z), np.fft.rfft(b & 32767, z)
    high = np.rint(np.fft.irfft(a1 * b1, z)[:n]).astype(np.int64) % MOD
    mid = np.rint(np.fft.irfft(a1 * b2 + a2 * b1, z)[:n]).astype(np.int64) % MOD
    low = np.rint(np.fft.irfft(a2 * b2, z)[:n]).astype(np.int64)
    return ((((high << 15) + mid) % MOD << 15) + low) % MOD


def main():
    N, K = map(int, input().split())
    r = 2 * N - K
    if r < 1:
        print(0)
        return
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], -1, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    answer = inv[N]
    F = np.array(fact, dtype=np.int64)
    G = np.array(inv, dtype=np.int64)

    def shift(f, m):  # f(x + m)
        n = len(f)
        power = [1] * n
        for i in range(1, n):
            power[i] = power[i - 1] * m % MOD
        a = f * F[:n] % MOD
        b = np.array(power, dtype=np.int64) * G[:n] % MOD
        return times(a[::-1], b)[:n][::-1] * G[:n] % MOD

    def add_one(f, c):  # f(x) × (x + c)
        g = np.zeros(len(f) + 1, dtype=np.int64)
        g[1:] = f
        g[:-1] += f * c % MOD
        return g % MOD

    if N == 1:
        print(1)
        return
    f = np.array([0, 1], dtype=np.int64)
    m = 1
    for k in range(N.bit_length() - 2, -1, -1):
        g = shift(f, m)
        odd = N >> k & 1
        if odd:
            g = add_one(g, 2 * m)
        if k == 0:  # 最後は、x^r の係数だけ
            low = max(0, r - len(g) + 1)
            high = min(r, len(f) - 1)
            c = (f[low:high + 1] * g[r - high:r - low + 1][::-1] % MOD).sum()
            print(int(c) % MOD * answer % MOD)
            return
        f = times(f, g)
        m = 2 * m + odd


main()
```

計算量：O(N log N)

## 間違えやすいところ

- r が 1 より小さい（K が 2N 以上の）ときは、確率 0 です。

## 覚えておきたいこと

ランダムな順列の「最大の更新が r 回」は、**x(x+1)…(x+N−1) の係数**（スターリング数）。倍々に求められる。
