# ABC307 Ex - Marquee

[問題ページ](https://atcoder.jp/contests/abc307/tasks/abc307_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「違いの2乗」の合計を FFT で求める**

## 問題の要約

長さ L の文字列 S が、幅 W の電光掲示板を右から左へ流れ、`L + W − 1` 通りの表示を繰り返します。長さ W の文字列 P（「_」は何でもよい、「.」は何も表示されない）と合う表示は何通りありますか。

- L ≤ W ≤ 3×10^5

## 考え方

S の後ろに「.」を W − 1 個付けた、長さ `n = L + W − 1` の**輪**の文字列を T とします。k 番目の表示は、T の k 文字目から W 文字分です。

### 合っているかを数で表す

文字を数に直します（「.」は 0、英字は 1〜52）。P の i 文字目について、「_」なら重み w = 0、それ以外は w = 1 とします。

```
D(k) = Σ_i w_i × (P_i − T_{i+k})²
```

とすると、合っているとき、そのときだけ `D(k) = 0` です。

### 展開する

```
D(k) = Σ w_i P_i²  −  2 Σ w_i P_i T_{i+k}  +  Σ w_i T²_{i+k}
```

2つ目と3つ目は、「ずらしながら掛けて足す」形なので、**FFT** で全部の k についてまとめて求まります。輪は、T を1周と少し並べておけば、普通の列として計算できます。

## 小さい例で確認

入力
```text
3 5
ABC
..___
```

出力
```text
3
```

「C....」は合わず、「....A」「...AB」「..ABC」の3通りです。

## コード

```python
import numpy as np

L, W = map(int, input().split())
S = input()
P = input()
letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
number = {c: i + 1 for i, c in enumerate(letters)}
number["."] = number["_"] = 0
n = L + W - 1
def fast_size(n):  # n 以上で、2, 3, 5 だけの積になる数（FFT が速い）
    while True:
        m = n
        for p in (2, 3, 5):
            while m % p == 0:
                m //= p
        if m == 1:
            return n
        n += 1


size = fast_size(n + W)
T = np.zeros(size)
T[:L] = T[n:n + L] = [number[c] for c in S]  # 輪を 1 周と少し
T[n + W:] = 0
weight = np.zeros(size)
weight[:W] = [c != "_" for c in P]
Q = np.zeros(size)
Q[:W] = [number[c] for c in P]


def slide(a, b):  # c[k] = Σ a[i] * b[i + k]
    return np.fft.irfft(np.conj(np.fft.rfft(a)) * np.fft.rfft(b), size)[:n]


D = (Q * Q).sum() - 2 * slide(Q, T) + slide(weight, T * T)
print(int((np.rint(D) == 0).sum()))
```

計算量：O(W log W)

## 間違えやすいところ

- FFT の結果は小数なので、四捨五入してから 0 とくらべます。

## 覚えておきたいこと

「何でもよい文字」のある文字列の一致は、**差の2乗の合計を FFT** で調べる。
