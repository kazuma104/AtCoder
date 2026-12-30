# ABC331 G - Collect Them All

[問題ページ](https://atcoder.jp/contests/abc331/tasks/abc331_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「全部そろう」を「どれか出る」に直す**

## 問題の要約

N 枚のカードに 1〜M が書かれていて、i は C_i 枚あります。1枚引いてはもどすことを繰り返し、全部の種類が出るまでの回数の期待値を求めてください（mod 998244353）。

- M ≤ N ≤ 2×10^5

## 考え方

### 最大を最小に直す

「全部の種類が出る時刻」は、「種類 i が初めて出る時刻」の**最大値**です。最大値の期待値は、集合ごとの**最小値**の期待値から計算できます（min-max 包除原理）。

```
E[最大] = Σ_{S ≠ 空} (−1)^{|S|+1} × E[S のどれかが初めて出る時刻]
```

S のどれかが出る確率は `（S のカードの枚数） ÷ N` なので、その時刻の期待値は `N ÷ （S の枚数）` です。

### 枚数ごとにまとめる

S の枚数の合計が s になるものの符号の合計は、

```
(1 − x^{C_1}) (1 − x^{C_2}) … (1 − x^{C_M})
```

の `x^s` の係数で分かります。

### 掛け算

同じ C が k 個あるときは、`(1 − x^C)^k` を二項係数ですぐに作れます。違う C の種類は、合計が N なので約630個以下です。次数の小さいものから順に2つずつ、FFT で掛けていきます。

## 小さい例で確認

入力
```text
2 2
1 1
```

出力
```text
3
```

1枚目の後、もう1種類が出るまで平均2回です。

## コード

```python
from heapq import heapify, heappush, heappop
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N, M = map(int, input().split())
C = list(map(int, input().split()))
inv = [0, 1] + [0] * N
for i in range(2, N + 1):
    inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
count = {}
for c in C:
    count[c] = count.get(c, 0) + 1
polys = []
for number, (c, k) in enumerate(count.items()):
    f = np.zeros(c * k + 1, dtype=np.int64)
    x = 1
    for i in range(k + 1):  # (1 - x^c)^k
        f[c * i] = x
        x = -x * (k - i) % MOD * inv[i + 1] % MOD if i < k else 0
    polys.append((len(f), number, f))
heapify(polys)
number = len(polys)
while len(polys) > 1:
    _, _, f = heappop(polys)
    _, _, g = heappop(polys)
    h = convolve(f, g)
    heappush(polys, (len(h), number, h))
    number += 1
f = polys[0][2].tolist()
print(-sum(f[s] * inv[s] for s in range(1, N + 1)) * N % MOD)
```

計算量：O(N log² N)

## 間違えやすいところ

- 係数の符号は `(−1)^{|S|}` で、公式の符号と反対なので、最後にマイナスを付けます。

## 覚えておきたいこと

「全部そろうまで」の期待値は、**min-max 包除原理**で「どれか1つが出るまで」に直す。
