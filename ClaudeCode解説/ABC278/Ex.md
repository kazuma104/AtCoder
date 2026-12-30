# ABC278 Ex - make 1

[問題ページ](https://atcoder.jp/contests/abc278/tasks/abc278_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1を作れないように選ぶ列を数える**

## 問題の要約

0〜2^B − 1 のカードが1枚ずつあります。1枚ずつ選んで A の後ろに並べ、「A のいくつかを選んで XOR を 1 にできる」ようになったら終わります。終わったときの A で、長さが N のものは何通りありますか（998244353 で割った余り）。

- N ≤ 2×10^5、B ≤ 10^7

## 考え方

### 言いかえ

`f(n)` = 違う n 枚を順に選び、XOR で 1 を**作れない**列の個数、とします。長さ N で終わるのは、「N − 1 枚では作れず、N 枚目で作れる」列なので、

```
答え = f(N − 1) × (2^B − (N − 1)) − f(N)
```

### 同じカードを使ってもよいとき

同じカードを何度選んでもよいときの個数を `F(k)` とします。数を0と1の並び（ベクトル）と見て、列の「独立な本数」を r とすると、

- 独立な r 本を、1 を作れないように選ぶ方法：`a_r = Π_{i=1}^{r} (2^B − 2^i)`
- k 個の列から、r 本の独立な列への対応のさせ方：`[k]! ÷ ([r]! [k − r]!)`（`[n]! = Π (2^i − 1)` とした二項係数）

なので、

```
F(k) = [k]! × Σ_r (a_r ÷ [r]!) × (1 ÷ [k − r]!)
```

です。これは畳み込みなので、FFT で全部の k について一度に求まります。

### 違うカードだけに直す

`x(x−1)…(x−n+1)` を展開した x^k の係数を `s(n, k)` とすると、

```
f(n) = Σ_k s(n, k) × F(k)
```

です（「全部違う」の数え方を、「自由に選ぶ」の数え方で表す公式。x 種類から違う n 個を選ぶ方法が `x(x−1)…(x−n+1)` であることと同じ理由）。係数は、多項式を半分ずつ掛けて求めます。

## 小さい例で確認

入力
```text
2 2
```

出力
```text
5
```

(0,1), (2,1), (3,1), (2,3), (3,2) の5通りです。

## コード

```python
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける（何行でも同時に）
    n = f.shape[-1] + g.shape[-1] - 1
    size = 1 << max(1, (n - 1).bit_length())
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[..., :n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[..., :n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[..., :n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N, B = map(int, input().split())
total = pow(2, B, MOD)
q_fact = [1] * (N + 1)  # Π (2^i - 1)
independent = [1] * (N + 1)  # Π (2^B - 2^i)
power = 1
for i in range(1, N + 1):
    power = power * 2 % MOD
    q_fact[i] = q_fact[i - 1] * (power - 1) % MOD
    independent[i] = independent[i - 1] * (total - power) % MOD
inverse = [1] * (N + 1)
inverse[N] = pow(q_fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inverse[i - 1] = inverse[i] * (pow(2, i, MOD) - 1) % MOD

inv = np.array(inverse, dtype=np.int64)
F = convolve(np.array(independent, dtype=np.int64) * inv % MOD, inv)[:N + 1]
F = F * np.array(q_fact, dtype=np.int64) % MOD

# x(x-1)...(x-(N-2)) の係数
size = 1
while size < N:
    size *= 2
P = np.zeros((size, 2), dtype=np.int64)
P[:, 0] = 1
P[:N - 1, 0] = -np.arange(N - 1) % MOD
P[:N - 1, 1] = 1
while len(P) > 1:
    P = convolve(P[::2], P[1::2])
before = P[0][:N]  # N - 1 個のとき
after = np.zeros(N + 1, dtype=np.int64)  # さらに (x - (N-1)) を掛ける
after[1:] = before
after[:N] = (after[:N] - before * (N - 1)) % MOD

f1 = int((before * F[:N] % MOD).sum() % MOD)
f2 = int((after * F % MOD).sum() % MOD)
print((f1 * (total - (N - 1)) - f2) % MOD)
```

計算量：O(N log² N)

## 間違えやすいところ

- 0 のカードもあります。0 を選んでも、作れる数は増えません。

## 覚えておきたいこと

「全部違う」数え方は、**自由に選ぶ数え方**を求めてから、`x(x−1)…` の係数で直す。
