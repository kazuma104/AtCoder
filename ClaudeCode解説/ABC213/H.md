# ABC213 H - Stroll

[問題ページ](https://atcoder.jp/contests/abc213/tasks/abc213_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：分割統治で畳み込む**

## 問題の要約

N 個の地点を M 組の道が結びます。組ごとに、長さ d の道が p_{i,d} 本あります。自宅を出て、ちょうど T キロ歩いて自宅に戻るコースは何通りですか（998244353 で割った余り）。

- N, M ≤ 10、T ≤ 4×10^4

## 考え方

`dp[v][t]` = ちょうど t キロ歩いて地点 v にいる方法の数、とします。

```
dp[v][t] = Σ（v につながる組）Σ（長さ d） dp[u][t−d] × p[d]
```

これは畳み込みの形ですが、右辺にも dp があるので、一度に計算できません。

### 分割統治

時間の範囲 [l, r) を半分に分けます（真ん中を m とする）。

1. 前半 [l, m) の dp を求める
2. **前半から後半への影響**を、畳み込み（FFT）でまとめて加える
3. 後半 [m, r) の dp を求める

これを繰り返せば、全体で O(T log² T) になります。範囲が短くなったら（32 以下）、1つずつ直接計算します。

### 余りのある FFT

値が大きいので、数を「上の位」と「下15ビット」に分けて FFT します。道の本数 p の FFT は、範囲の長さごとに1回だけ計算すれば使い回せます。

## 小さい例で確認

入力
```text
2 1 2
1 2 1 0
```

出力
```text
1
```

長さ1の道で行って戻る1通りです。

## コード

```python
import sys
import numpy as np

MOD = 998244353
data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, T = data[:3].tolist()
table = data[3:].reshape(M, T + 2)

SIZE = 32
while SIZE < T + 1:
    SIZE *= 2
P = np.zeros((M, SIZE), dtype=np.int64)  # P[i][d] = 長さ d の道の数
P[:, 1:T + 1] = table[:, 2:]
# 両方の向き
start = np.concatenate([table[:, 0], table[:, 1]]) - 1
end = np.concatenate([table[:, 1], table[:, 0]]) - 1
PP = np.concatenate([P, P])

dp = np.zeros((N, SIZE), dtype=np.int64)
dp[0, 0] = 1
saved = {}  # 長さごとの、P の FFT


def to_int(x, length):
    return np.rint(np.fft.irfft(x, length)).astype(np.int64) % MOD


def solve(l, r):
    if l > T:
        return
    length = r - l
    if length == 32:  # 短いので直接計算
        for t in range(l + 1, r):
            k = t - l
            values = dp[start, l:t] * PP[:, k:0:-1] % MOD
            np.add.at(dp[:, t], end, values.sum(axis=1))
            dp[:, t] %= MOD
        return
    m = (l + r) // 2
    solve(l, m)

    # 前半から後半への影響
    if length not in saved:
        saved[length] = (np.fft.rfft(P[:, :length] >> 15), np.fft.rfft(P[:, :length] & 32767))
    P1, P0 = saved[length]
    D1 = np.fft.rfft(dp[:, l:m] >> 15, length)
    D0 = np.fft.rfft(dp[:, l:m] & 32767, length)
    high = np.zeros_like(D1)
    middle = np.zeros_like(D1)
    low = np.zeros_like(D1)
    for i in range(2 * M):
        u, v, e = start[i], end[i], i % M
        high[v] += D1[u] * P1[e]
        middle[v] += D1[u] * P0[e] + D0[u] * P1[e]
        low[v] += D0[u] * P0[e]
    result = to_int(high, length) * pow(2, 30, MOD) + to_int(middle, length) * 32768 + to_int(low, length)
    dp[:, m:r] = (dp[:, m:r] + result[:, m - l:]) % MOD
    solve(m, r)


solve(0, SIZE)
print(int(dp[0, T]))
```

計算量：O(MT log² T)

## 間違えやすいところ

- 前半の dp が全部決まってからでないと、後半への影響を計算できません。

## 覚えておきたいこと

自分自身が出てくる畳み込みは、**半分に分けて、前半→後半の影響**を FFT で加える。
