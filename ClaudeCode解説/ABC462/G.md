# ABC462 G - Completely Wrong

[問題ページ](https://atcoder.jp/contests/abc462/tasks/abc462_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：当たる組の選び方を多項式で掛け、包除原理**

## 問題の要約

N 個のボール（色 C_i）を、ランダムな順に1つずつ取り出します。k 回目の色が G_k なら 1 点です。合計が 0 点になる確率を、998244353 で割った余りの形で求めてください。

- N ≤ 2×10^5

## 考え方

取り出す順番は `N!` 通りです。「どの回も色が当たらない」順番を数えます。

### 包除原理

「当たる回」を j 個、先に決めてしまう方法（どのボールがどの回に来るかも決める）の個数を `R_j` とすると、残りは自由に `(N − j)!` 通りなので、

```
0 点の順番 = Σ_j (−1)^j × R_j × (N − j)!
```

### R_j を求める

色ごとに独立です。ある色のボールが c 個、その色を当てたい回が g 回あるとき、j 組を決める方法は、

```
C(c, j) × C(g, j) × j!
```

これを係数にした多項式を、色の全部について**掛け合わせる**と、`x^j` の係数が R_j です。

多項式の次数の合計は N 以下です。次数が近いものを、2つずつ、トーナメントのように掛けます。同じ大きさにそろえて並べれば、numpy の FFT で、まとめて掛けられます。

## 小さい例で確認

入力
```text
3
1 1 2
1 2 3
```

出力
```text
332748118
```

6 通りのうち、1 回目が 2 で、2 回目が 1 である 2 通りです。

## コード

```python
import sys
import numpy as np

MOD = 998244353


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    c = np.bincount(data[1:N + 1], minlength=N + 1).tolist()
    g = np.bincount(data[N + 1:], minlength=N + 1).tolist()
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], -1, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    # 次数が 2^h 以下の多項式を、groups[h] に集める
    groups = [[] for _ in range(20)]
    for x, y in zip(c, g):
        m = min(x, y)
        if m == 0:
            continue
        s = fact[x] * fact[y] % MOD
        poly = [s * inv[x - j] % MOD * inv[y - j] % MOD * inv[j] % MOD for j in range(m + 1)]
        # C(x, j) C(y, j) j! = x! y! / ((x-j)! (y-j)! j!)
        groups[(m - 1).bit_length()].append(poly)
    now = np.ones((1, 1), dtype=np.int64)
    now = np.pad(now, ((0, 0), (0, 1)))
    h = 0
    while True:
        size = (1 << h) + 1
        extra = np.zeros((len(groups[h]), size), dtype=np.int64)
        for i, poly in enumerate(groups[h]):
            extra[i, :len(poly)] = poly
        now = np.concatenate((now, extra))
        if len(now) == 1 and not any(groups[h + 1:]):
            break
        if len(now) % 2:
            one = np.zeros((1, size), dtype=np.int64)
            one[0, 0] = 1
            now = np.concatenate((now, one))
        # 2 つずつ掛ける（15 ビットずつに分けて FFT）
        a, b = now[::2], now[1::2]
        z = 4 << h
        a1, a2 = np.fft.rfft(a >> 15, z), np.fft.rfft(a & 32767, z)
        b1, b2 = np.fft.rfft(b >> 15, z), np.fft.rfft(b & 32767, z)
        high = np.rint(np.fft.irfft(a1 * b1, z)).astype(np.int64) % MOD
        mid = np.rint(np.fft.irfft(a1 * b2 + a2 * b1, z)).astype(np.int64) % MOD
        low = np.rint(np.fft.irfft(a2 * b2, z)).astype(np.int64)
        now = ((((high << 15) + mid) % MOD << 15) + low) % MOD
        h += 1
        now = now[:, :(1 << h) + 1]
    ans = 0
    for j, r in enumerate(now[0].tolist()):
        if r:
            ans += (-1) ** j * r * fact[N - j]
    print(ans * inv[N] % MOD)


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- 小さい多項式を1つずつ FFT で掛けると、呼び出しの回数が多くて遅くなります。

## 覚えておきたいこと

「1つも当たらない」は、**当たる組を先に選ぶ包除原理**。色ごとの選び方は、多項式の積でまとめる。
