# ABC225 H - Social Distance 2

[問題ページ](https://atcoder.jp/contests/abc225/tasks/abc225_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：間隔の積を母関数で**

## 問題の要約

N 個の椅子に M 人が座ります。スコアは「隣り合う人の間隔の積」です。K 人の場所はもう決まっています。残りの人の全部の座り方について、スコアの合計を求めてください（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

### 区切って考える

決まっている人で、椅子の列を区切ります。区切りごとに、「k 人が間に座ったときの、間隔の積の合計」を求めて、組み合わせます。

### 1つの区切りの公式

間隔 d に重み d が付くので、間隔1つ分の母関数は `x + 2x² + 3x³ + ... = x ÷ (1−x)²` です。これを使うと、

- **決まっている2人の間**（場所の差 L）に k 人：間隔は k+1 個。合計は `C(L + k, 2k + 1)`
- **端**（外側の椅子が L 個）に k 人：一番外の人の外側は重み 1。合計は `C(L + k, 2k)`
- 決まっている人がいないとき：`C(N + M − 1, 2M − 1)`

### 組み合わせる

区切りごとに、「k 人のときの合計」を並べた多項式を作り、全部掛けます。`x^(M−K)` の係数が、全体での合計です。長さの合計は N くらいなので、短いものから順に **FFT** で掛ければ間に合います。

最後に、残りの M−K 人の並び方 `(M−K)!` を掛けます。

## 小さい例で確認

入力
```text
3 2 0
```

出力
```text
8
```

椅子の組 (1,2) が1、(2,3) が1、(1,3) が2で合計4。2人の入れ替えで2倍です。

## コード

```python
import numpy as np
from heapq import heapify, heappush, heappop

N, M, K = map(int, input().split())
A = list(map(int, input().split())) if K > 0 else []
MOD = 998244353

SIZE = 2 * N + 5
fact = [1] * SIZE
for i in range(1, SIZE):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * SIZE
inv[-1] = pow(fact[-1], MOD - 2, MOD)
for i in range(SIZE - 1, 0, -1):
    inv[i - 1] = inv[i] * i % MOD


def comb(n, r):
    return fact[n] * inv[r] % MOD * inv[n - r] % MOD if 0 <= r <= n else 0


def multiply(f, g):
    if min(len(f), len(g)) <= 16:  # 短いときは、そのまま計算
        h = [0] * (len(f) + len(g) - 1)
        for i, a in enumerate(f):
            for j, b in enumerate(g):
                h[i + j] += a * b
        return [x % MOD for x in h]
    size = 1
    while size < len(f) + len(g) - 1:
        size *= 2
    f = np.array(f, dtype=np.int64)
    g = np.array(g, dtype=np.int64)
    # 上の位と下 15 ビットに分ける
    f1, f0 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g0 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)

    def back(x):
        return np.rint(np.fft.irfft(x, size)).astype(np.int64) % MOD

    h = back(f1 * g1) * pow(2, 30, MOD) + back(f1 * g0 + f0 * g1) * 32768 + back(f0 * g0)
    return (h[:len(f) + len(g) - 1] % MOD).tolist()


if K == 0:
    ans = comb(N + M - 1, 2 * M - 1)
else:
    polys = []
    for L in (A[0] - 1, N - A[-1]):  # 両端
        polys.append([comb(L + k, 2 * k) for k in range(L + 1)])
    for a, b in zip(A, A[1:]):  # 間
        L = b - a
        if L > 1:
            polys.append([comb(L + k, 2 * k + 1) for k in range(L)])
    heap = [(len(p), i) for i, p in enumerate(polys)]
    heapify(heap)
    while len(heap) > 1:  # 短いものから掛ける
        _, i = heappop(heap)
        _, j = heappop(heap)
        polys[i] = multiply(polys[i], polys[j])
        polys[j] = None
        heappush(heap, (len(polys[i]), i))
    result = polys[heap[0][1]]
    ans = result[M - K] if M - K < len(result) else 0
print(ans * fact[M - K] % MOD)
```

計算量：O(N log² N)

## 間違えやすいところ

- 人は区別するので、座る椅子を決めた後に、並び方の数を掛けます。

## 覚えておきたいこと

「間隔の積」の合計は、**母関数 x/(1−x)²** を使うと、組み合わせの数 C になる。
