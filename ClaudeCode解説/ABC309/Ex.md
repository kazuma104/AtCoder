# ABC309 Ex - Simple Path Counting Problem

[問題ページ](https://atcoder.jp/contests/abc309/tasks/abc309_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：壁を鏡に見立てて、輪の上の計算にする**

## 問題の要約

N 行 M 列のマスで、1行目のマス (1, A_i) から、毎回「左下・下・右下」のどれかへ進み、N 行目のマス (N, B_j) へ行く方法の数を、全部の (i, j) について合計してください（998244353 で割った余り）。

- N ≤ 10^9、M, K, L ≤ 10^5

## 考え方

### 壁をなくす

列 0 と列 M + 1 に着いてはいけない、と考えます。「**鏡**」の考え方を使うと、壁をなくせます。

列 A に +1 の駒、鏡にうつした列 −A に −1 の駒を置いて、同時に動かします。列 0 では、2つがいつも打ち消し合って 0 になるので、壁があるのと同じになります。

両側に壁があるので、鏡の像は `2(M + 1)` ごとに繰り返します。つまり、長さ `n = 2(M + 1)` の**輪**の上で、A の場所に +1、`n − A` の場所に −1 を置いて動かせばよいです。

### 動かす計算

1回動くことは、多項式 `x^(−1) + 1 + x` を掛けることです（輪なので `x^n = 1`）。だから、`(x^(−1) + 1 + x)^(N−1)` を求めます。

N が大きいので、繰り返し2乗法を使います。輪の上の掛け算は、普通に FFT で掛けた後、長さ n をこえた分を1周もどして足せばよいです。

### 合計

A の駒を全部同時に置いて動かし、最後に B_j の場所の値を足せばよいです。

## 小さい例で確認

入力
```text
3 2 1 2
1
1 2
```

出力
```text
4
```

列 1 から2回動いて、列 1 へ2通り、列 2 へ2通りです。

## コード

```python
import numpy as np

MOD = 998244353
N, M, K, L = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
B = np.array(input().split(), dtype=np.int64)
n = 2 * (M + 1)


def fast_size(n):  # n 以上で、2, 3, 5 だけの積になる数（FFT が速い）
    while True:
        m = n
        for p in (2, 3, 5):
            while m % p == 0:
                m //= p
        if m == 1:
            return n
        n += 1


size = fast_size(2 * n)


def multiply(f, g):  # 長さ n の輪の上の掛け算
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:2 * n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:2 * n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:2 * n]).astype(np.int64) % MOD
    h = (((a << 15) + b) % MOD * 32768 + c) % MOD
    return (h[:n] + h[n:]) % MOD  # はみ出した分を 1 周もどす


power = np.zeros(n, dtype=np.int64)
power[0] = 1
for bit in bin(N - 1)[2:]:
    power = multiply(power, power)
    if bit == "1":
        power = (power + np.roll(power, 1) + np.roll(power, -1)) % MOD
start = np.bincount(A, minlength=n) - np.bincount(n - A, minlength=n)
last = multiply(start % MOD, power)
print(int(last[B].sum() % MOD))
```

計算量：O(M log M log N)

## 間違えやすいところ

- N = 1 のときは動かないので、A と B が同じ列になる組の数が答えです。

## 覚えておきたいこと

「はみ出してはいけない」移動は、**鏡にうつしたマイナスの駒**を置くと、壁を忘れられる。
