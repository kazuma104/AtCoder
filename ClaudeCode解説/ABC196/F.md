# ABC196 F - Substring 2

[問題ページ](https://atcoder.jp/contests/abc196/tasks/abc196_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：違う文字の数をFFTで**

## 問題の要約

0 と 1 の文字列 S, T があります。T の文字を何文字か書き換えて、S のどこかの連続部分と同じにします。書き換える文字数の最小値を求めてください。

- |T| ≤ |S| ≤ 10^6

## 考え方

S のどこから T を合わせるか（最大100万通り）について、**違う文字の数**を全部求めたいです。1つずつくらべると、最大で約2500億回になってしまいます。

### 掛け算の形にする

文字が 0 か 1 なので、違うかどうかは

```
違う = s + t − 2 × s × t
```

と書けます（同じなら 0、違えば 1）。これを T の長さ分だけ足すと、

- s の合計 → S の累積和ですぐ分かる
- t の合計 → T の 1 の個数
- `s × t` の合計 → T を逆順にすると、**畳み込み**という計算になる

畳み込みは、**FFT**（高速フーリエ変換）を使えば O(N log N) で計算できます。numpy の `rfft` と `irfft` を使います。

## 小さい例で確認

入力
```text
0001
101
```

出力
```text
1
```

T を 001 に書き換えると、S の 2〜4文字目と同じです。

## コード

```python
import numpy as np

S = np.array([int(c) for c in input()], dtype=np.int64)
T = np.array([int(c) for c in input()], dtype=np.int64)
n, m = len(S), len(T)

size = 1
while size < n + m:
    size *= 2
# T を逆順にして畳み込む
product = np.fft.irfft(np.fft.rfft(S, size) * np.fft.rfft(T[::-1], size), size)
both = np.rint(product[m - 1:n]).astype(np.int64)  # 両方とも 1 の数

prefix = np.concatenate([[0], np.cumsum(S)])
ones = prefix[m:] - prefix[:n - m + 1]  # S の区間の中の 1 の数
print(int((ones + T.sum() - 2 * both).min()))
```

計算量：O(|S| log |S|)

## 間違えやすいところ

- FFT の結果は小数なので、四捨五入して整数に戻します。

## 覚えておきたいこと

「ずらしながら掛けて足す」計算は、**片方を逆順にして畳み込み**。
