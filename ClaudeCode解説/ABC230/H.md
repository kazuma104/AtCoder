# ABC230 H - Bullion

[問題ページ](https://atcoder.jp/contests/abc230/tasks/abc230_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：入れ子の袋の母関数**

## 問題の要約

1kg の袋に、重さ w_1〜w_K の金塊と、空でない袋を好きなだけ入れます。全体の重さが w kg となる、空でない袋の状態は何通りですか。w = 2〜W について答えてください（998244353 で割った余り）。

- W ≤ 2.5×10^5

## 考え方

### 式を作る

- `a[w]` = 重さ w の、空でない袋の種類の数
- `b[w]` = 袋に入れられる、重さ w の物の種類の数 = `a[w] + (重さ w の金塊があれば 1)`
- `h[n]` = 中身の重さの合計が n になる入れ方の数

袋自身が 1kg なので、`a[w] = h[w − 1]`（w ≥ 2）です。

### 何個でも入れられるとき

「b[w] 種類の物を、何個でも入れられる」ときの h は、次の式で求められることが知られています。

```
n × h[n] = Σ (i = 1〜n) c[i] × h[n − i]
c[i] = Σ (d は i の約数) d × b[d]
```

### 自分自身が出てくる畳み込み

c[n] を求めるには h[n−1] が必要で、h[n] には c[n] が必要です。小さい方から順にしか計算できません。

そこで**分割統治**を使います。範囲 [l, r) の前半を求めてから、前半が後半に与える影響を **FFT** でまとめて加えます。

- l = 0 のとき：`c の前半 × h の前半`
- l > 0 のとき：`c[l〜m] × h[0〜]` と `h[l〜m] × c[0〜]`（小さい番号の方はもう全部分かっている）

範囲が短くなったら、直接計算します。

## 小さい例で確認

入力
```text
4 1
1
```

出力
```text
1
2
4
```

2kg は {1}、3kg は {1,1} と {袋{1}} です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    W, K = data[0], data[1]
    MOD = 998244353
    gold = [0] * (W + 1)
    for w in data[2:]:
        gold[w] = 1

    BLOCK = 32
    SIZE = BLOCK
    while SIZE < W:
        SIZE *= 2
    c = [0] * (SIZE + 1)
    h = [0] * (SIZE + 1)
    total = [0] * (SIZE + 1)  # Σ c[i] h[n-i] の途中の値
    inverse = [0, 1] + [0] * SIZE
    for i in range(2, SIZE + 1):
        inverse[i] = (MOD - MOD // i) * inverse[MOD % i] % MOD
    HIGH = pow(2, 30, MOD)
    saved = {}  # 先頭の部分の FFT

    def split_fft(a, size):
        a = np.array(a, dtype=np.int64)
        return np.fft.rfft(a >> 15, size), np.fft.rfft(a & 32767, size)

    def back(x, size):
        return np.rint(np.fft.irfft(x, size)).astype(np.int64) % MOD

    def solve(l, r):
        if l >= W:
            return
        if r - l == BLOCK:
            for n in range(l, min(r, W)):
                if n == 0:
                    h[0] = 1
                    continue
                # c[n] を決める。a[n] = h[n-1]（n >= 2）
                b = gold[n] + (h[n - 1] if n >= 2 else 0)
                x = n * b % MOD
                for j in range(n, W, n):
                    c[j] += x
                c[n] %= MOD
                # この範囲の中同士の影響
                s = total[n]
                if l == 0:
                    for i in range(1, n + 1):
                        s += c[i] * h[n - i]
                else:
                    for i in range(l, n):
                        s += c[i] * h[n - i] + h[i] * c[n - i]
                    s += c[n]  # c[n] × h[0]
                h[n] = s * inverse[n] % MOD
            return
        m = (l + r) // 2
        solve(l, m)
        if m >= W:
            return
        size = r - l
        if l == 0:
            c1, c0 = split_fft(c[:m], size)
            h1, h0 = split_fft(h[:m], size)
            parts = [(c1, c0, h1, h0)]
        else:
            if size not in saved:
                saved[size] = split_fft(c[:size], size) + split_fft(h[:size], size)
            C1, C0, H1, H0 = saved[size]
            c1, c0 = split_fft(c[l:m], size)
            h1, h0 = split_fft(h[l:m], size)
            parts = [(c1, c0, H1, H0), (h1, h0, C1, C0)]
        high = sum(p * q for p, _, q, _ in parts)
        middle = sum(p * t + s * q for p, s, q, t in parts)
        low = sum(s * t for _, s, _, t in parts)
        result = (back(high, size) * HIGH + back(middle, size) * 32768 + back(low, size)) % MOD
        for i, x in enumerate(result[m - l:].tolist(), m):
            total[i] += x
        solve(m, r)

    solve(0, SIZE)
    print("\n".join(map(str, h[1:W])))


main()
```

計算量：O(W log² W)

## 間違えやすいところ

- 空の袋は、中に入れられません（a[1] = 0）。

## 覚えておきたいこと

入れ子の数え上げは、**母関数の式**を立て、自分自身が出てくる畳み込みは**分割統治 + FFT**。
