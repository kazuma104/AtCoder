# ABC291 G - OR Sum

[問題ページ](https://atcoder.jp/contests/abc291/tasks/abc291_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ビットごとに、重なりをまとめて数える**

## 問題の要約

長さ N の数列 A を好きな回数だけ回して、`Σ (A_i OR B_i)` を最大にしてください。

- N ≤ 5×10^5、値は 0〜31

## 考え方

`x OR y = x + y − (x AND y)` なので、合計は `ΣA + ΣB − Σ (A AND B)` です。A を回しても ΣA は変わらないので、**`Σ (A AND B)` を最小**にすればよいです。

### ビットごとに分ける

値は5ビットなので、ビットごとに考えます。ビット b について、k 回したときの重なりの個数は、

```
Σ_i a[i + k] × b[i]   （a, b は 0 か 1）
```

です。これは「ずらしながら掛けて足す」計算なので、**FFT** を使うと、全部の k について一度に求まります。

5つのビットの結果に `2^b` を掛けて足し、一番小さい k を選びます。

## 小さい例で確認

入力
```text
3
0 1 3
0 2 3
```

出力
```text
8
```

A を1回回して 1, 3, 0 とすると、1 + 3 + 3 = 7、2回回して 3, 0, 1 とすると、3 + 2 + 3 = 8 です。

## コード

```python
import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)
B = np.array(input().split(), dtype=np.int64)
size = 1
while size < 2 * N:
    size *= 2
total = np.zeros(size // 2 + 1, dtype=complex)
for b in range(5):
    x = np.fft.rfft((A >> b & 1).astype(float), size)
    y = np.fft.rfft((B[::-1] >> b & 1).astype(float), size)  # 逆順にして掛ける
    total += (1 << b) * (x * y)
c = np.rint(np.fft.irfft(total, size)).astype(np.int64)[:2 * N]
common = c[:N] + c[N:]  # 輪なので、はみ出した分を足す
print(int(A.sum() + B.sum() - common.min()))
```

計算量：O(N log N)

## 間違えやすいところ

- FFT の結果は小数なので、四捨五入して整数にもどします。

## 覚えておきたいこと

「ずらしながら掛けて足す」は**FFT**。ビットの計算は、ビットごとに 0 と 1 の列にする。
