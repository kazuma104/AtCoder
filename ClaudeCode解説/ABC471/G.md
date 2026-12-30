# ABC471 G - Caeser Syllables

[問題ページ](https://atcoder.jp/contests/abc471/tasks/abc471_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣同士の組の個数を数え、差ごとに FFT でずらす**

## 問題の要約

記号 0〜K−1 のうち、V_j = 1 のものが母音です。長さ N の列 A について、k = 0〜K−1 のそれぞれで、`(A_i + k) mod K` の列の音節数（続いた母音のかたまりの個数）を求めてください。A は、決められた計算で作られます。

- N ≤ 7×10^6、K ≤ 2300

## 考え方

### 音節数

かたまりの個数は、

```
（母音の個数） − （母音が隣り合う場所の個数）
```

です。1つのかたまりの中では、隣り合う場所が、個数より 1 少ないからです。

### 組の個数だけが大切

`c[a][b]` = 「a の次が b」である場所の個数、とします。引く方の数は、

```
Σ_{a, b} c[a][b] × V[a + k] × V[b + k]
```

です。b = a + d と、**差 d** で書くと、`V[a + k] V[a + d + k]` は、d ごとに決まる列 `W_d[x] = V[x] V[x + d]` を、k だけずらしたものです。

d ごとに、「列と、ずらした列を掛けて足す」計算は **FFT** でできます。周波数の形のままで d の全部を足し、最後に1回だけもどします。FFT は、長さ K を 2K 回くらいです。

### A を作る

`state` の計算は、「× a + c」のくり返しです。n 個先は「× a^n + （定数）」と書けるので、最初の n 個が分かれば、次の n 個をまとめて計算できます。numpy で、個数を2倍ずつ増やします（64 ビットをこえた分は、自動で消える）。

## 小さい例で確認

入力
```text
5 3 0 5
0 1 1 2 0
1 0 1
```

出力
```text
2
1
2
```

k = 0 では、母音は 0 と 2 で、o x x o o（o が母音）なので 2 です。k = 1 では x o o o x です。

## コード

```python
import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N, K, seed, M = map(int, data[:4])
    A = np.empty(N, dtype=np.int64)
    A[:M] = np.array(data[4:4 + M], dtype=np.int64)
    V = np.array(data[4 + M:], dtype=np.float64)
    if N > M:
        n = N - M
        state = np.empty(n, dtype=np.uint64)
        state[0] = seed
        mask = (1 << 64) - 1
        a, c = 6364136223846793005, 2026081520260815  # m 個先へ進む式
        m = 1
        while m < n:
            k = min(m, n - m)
            state[m:m + k] = state[:k] * np.uint64(a) + np.uint64(c)
            a, c = a * a & mask, (a * c + c) & mask
            m *= 2
        low = np.uint64((1 << 32) - 1)
        x = (((state >> np.uint64(18)) ^ state) >> np.uint64(27)) & low
        r = state >> np.uint64(59)
        y = ((x >> r) + (x << (np.uint64(32) - r))) & low
        A[M:] = (y % np.uint64(K)).astype(np.int64)
    single = np.bincount(A, minlength=K).astype(np.float64)
    pairs = np.bincount(A[:-1] * K + A[1:], minlength=K * K).reshape(K, K)
    # 答えの周波数の形。Σ c[a] V[a + k] は、共役を掛ける
    total = np.conj(np.fft.rfft(single)) * np.fft.rfft(V)
    index = np.arange(K)
    double = np.concatenate((V, V))
    B = 256
    for s in range(0, K, B):  # 差 d をまとめて計算する
        d = np.arange(s, min(s + B, K))[:, None]
        c = pairs[index, (index + d) % K].astype(np.float64)
        w = V * double[index + d]
        total -= (np.conj(np.fft.rfft(c)) * np.fft.rfft(w)).sum(axis=0)
    ans = np.rint(np.fft.irfft(total, K)).astype(np.int64)
    print("\n".join(map(str, ans.tolist())))


main()
```

計算量：O(N + K² log K)

## 間違えやすいところ

- state は、最初の M 個の間は進みません。

## 覚えておきたいこと

隣同士だけの問題は、**(a, b) の組の個数の表**にまとめる。全部をずらす計算は、差ごとの FFT。
