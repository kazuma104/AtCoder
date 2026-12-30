# ABC481 G - Half-Baked

[問題ページ](https://atcoder.jp/contests/abc481/tasks/abc481_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「x より小さい個数」の式を、分割統治でまとめて足す**

## 問題の要約

N 枚のパンケーキの大きさは、それぞれ半々の確率で A_i か B_i（A_i < B_i）です。小さい順に並べたときの k 番目の大きさの平均 f(k) について、`f(k) × 2^N` を 998244353 で割った余りを、全部の k について求めてください。

- N ≤ 120000

## 考え方

### しきい値ごとに考える

平均は、`f(k) = Σ_{x ≥ 1}（k 番目が x 以上の確率）` です。「k 番目が x 以上」とは、「x より小さいものが **k − 1 個以下**」です。

x を決めると、パンケーキは 3 種類に分かれます。

- `B_i < x`：必ず小さい（c 枚）
- `A_i < x ≤ B_i`：半々で小さい（h 枚）
- `x ≤ A_i`：小さくない

2^N 倍した「小さいものがちょうど m 個」の数は、`2^{N−h} × C(h, m − c)` です。これは、多項式 `2^{N−h} x^c (1 + x)^h` の係数です。

x が動いて、値のどれかを通りすぎるときだけ (c, h) が変わるので、2N 個の区間ごとに、「区間の幅」を掛けて足します。最後に、m についての累積和を取れば、答えです。

### 多項式の和

```
Σ_t w_t x^{c_t} (1 + x)^{h_t}
```

を求めます。t が 1 進むと、h が 1 増えるか、「c が 1 増えて h が 1 減る」かなので、近い t では、c も h も近い値です。

**分割統治**で、範囲ごとに、共通の `x^c (1 + x)^h`（c と h の最小）をくくり出した残りの多項式を持ちます。次数は、範囲の長さくらいです。2つの範囲を合わせるときは、足りない `(1 + x)^d` を FFT で掛けて、x^c の分だけずらして足します。

小さい範囲（64 個）は、二項係数の表から直接計算します。

## 小さい例で確認

入力
```text
2
1 2
1 3
```

出力
```text
5
9
```

(1,1), (1,3), (2,1), (2,3) の小さい方の合計は 1 + 1 + 1 + 2 = 5 です。

## コード

```python
import sys
import numpy as np

MOD = 998244353


def times(a, b):  # 多項式の積（15 ビットずつに分けて FFT）
    n = len(a) + len(b) - 1
    z = 1 << (n - 1).bit_length()
    a1, a2 = np.fft.rfft(a >> 15, z), np.fft.rfft(a & 32767, z)
    b1, b2 = np.fft.rfft(b >> 15, z), np.fft.rfft(b & 32767, z)
    high = np.rint(np.fft.irfft(a1 * b1, z)[:n]).astype(np.int64) % MOD
    mid = np.rint(np.fft.irfft(a1 * b2 + a2 * b1, z)[:n]).astype(np.int64) % MOD
    low = np.rint(np.fft.irfft(a2 * b2, z)[:n]).astype(np.int64)
    return ((((high << 15) + mid) % MOD << 15) + low) % MOD


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], -1, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    I = np.array(inv, dtype=np.int64)
    power = [1] * (N + 1)
    for i in range(1, N + 1):
        power[i] = power[i - 1] * 2 % MOD
    # 値の小さい順に、A なら 0、B なら 1
    events = sorted([2 * a for a in data[1::2]] + [2 * b + 1 for b in data[2::2]])
    c = h = 0
    before = 0
    C, H, W = [], [], []
    for e in events:
        x = e >> 1
        C.append(c)
        H.append(h)
        W.append((x - before) * power[N - h] % MOD)
        before = x
        if e & 1:
            c += 1
            h -= 1
        else:
            h += 1

    B = 64
    table = np.zeros((B + 1, 2 * B + 2), dtype=np.int64)  # 二項係数（右の方は 0）
    table[0, 0] = 1
    for n in range(1, B + 1):
        table[n] = table[n - 1]
        table[n, 1:] += table[n - 1, :-1]
        table[n] %= MOD
    nodes = []  # (c, h, 多項式)
    column = np.arange(2 * B + 1)
    for s in range(0, 2 * N, B):
        cs = np.array(C[s:s + B])
        hs = np.array(H[s:s + B])
        ws = np.array(W[s:s + B], dtype=np.int64)
        c0, h0 = int(cs[0]), int(hs.min())
        size = int((cs + hs).max()) - c0 - h0 + 1
        k = column[:size] - (cs - c0)[:, None]  # マイナスなら、表の右はしの 0 を見る
        k[k < 0] = -1
        rows = table[(hs - h0)[:, None], k]
        nodes.append((c0, h0, (rows * ws[:, None] % MOD).sum(axis=0) % MOD))

    def raise_to(poly, d):  # poly × (1 + x)^d
        if d == 0:
            return poly
        return times(poly, fact[d] * I[:d + 1] % MOD * I[:d + 1][::-1] % MOD)

    while len(nodes) > 1:
        new = []
        for i in range(0, len(nodes) - 1, 2):
            c1, h1, p1 = nodes[i]
            c2, h2, p2 = nodes[i + 1]
            h0 = min(h1, h2)
            p1 = raise_to(p1, h1 - h0)
            p2 = raise_to(p2, h2 - h0)
            d = c2 - c1
            p = np.zeros(max(len(p1), len(p2) + d), dtype=np.int64)
            p[:len(p1)] = p1
            p[d:d + len(p2)] += p2
            new.append((c1, h0, p % MOD))
        if len(nodes) % 2:
            new.append(nodes[-1])
        nodes = new
    poly = raise_to(nodes[0][2], nodes[0][1])
    ans = np.zeros(N, dtype=np.int64)
    m = min(N, len(poly))
    ans[:m] = poly[:m]
    print("\n".join(map(str, (np.cumsum(ans) % MOD).tolist())))


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- 答えは 2^N 倍したものなので、割り算は必要ありません。

## 覚えておきたいこと

順位の平均は、**「x より小さい個数」をしきい値ごとに**考える。少しずつ変わる多項式の和は、共通部分をくくって分割統治。
