# ABC247 Ex - Rearranging Problem

[問題ページ](https://atcoder.jp/contests/abc247/tasks/abc247_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：入れかえの回数を多項式で数える**

## 問題の要約

N 人が並び、人 i の服の色は c_i です。2人を入れかえることを、ちょうど K 回行った後、並んだ服の色が最初と全く同じでした。人の並び方としてあり得るのは何通りですか（998244353 で割った余り）。

- N ≤ 2×10^5、K ≤ 10^9

## 考え方

### 入れかえの回数

ある並び方にするために必要な最小の回数は、`N − (輪の数)` です。それより2回多い回数も、同じ2人を2回入れかえればできます。だから条件は、

- 最小の回数が K 以下で、**K と偶奇が同じ**

### 色ごとに数える

同じ色の人同士だけで入れかわります。c 人の並び方を「最小の回数」ごとに数えると、次の多項式の係数になることが知られています（第1種スターリング数）。

```
(1 + 0x)(1 + 1x)(1 + 2x) … (1 + (c−1)x)
```

全部の色について掛け合わせると、N 個の `(1 + ix)` の積です。

### 速く掛ける

N 個の1次式を、**2つずつ組にして**掛けていくと、log N 段で終わります。多項式の掛け算は **FFT** で行います。numpy なら、同じ長さの多項式をまとめて計算できます。

定数の部分はいつも 1 なので、`1 + x × A(x)` の A だけを持つと、長さがちょうど2倍ずつになって扱いやすくなります。

## 小さい例で確認

入力
```text
3 1
1 1 1
```

出力
```text
3
```

1回の入れかえでできる並び方は3通りです。

## コード

```python
import numpy as np

MOD = 998244353
N, K = map(int, input().split())
C = list(map(int, input().split()))

count = [0] * (N + 1)
factors = []
for c in C:
    factors.append(count[c])  # その色の i 人目なら (1 + ix)
    count[c] += 1


def multiply(a, b):
    # 行ごとの多項式の掛け算（15 ビットずつに分けて FFT）
    n = 2 * a.shape[1]
    a1, a0, b1, b0 = [np.fft.rfft(x, n) for x in (a >> 15, a & 32767, b >> 15, b & 32767)]
    high = np.rint(np.fft.irfft(a1 * b1, n)).astype(np.int64) % MOD
    middle = np.rint(np.fft.irfft(a1 * b0 + a0 * b1, n)).astype(np.int64) % MOD
    low = np.rint(np.fft.irfft(a0 * b0, n)).astype(np.int64) % MOD
    return (high * (2**30 % MOD) + middle * 2**15 + low) % MOD


size = 1
while size < N:
    size *= 2
# 1 + x * A(x) の A を、行ごとに持つ
A = np.array(factors + [0] * (size - N), dtype=np.int64).reshape(size, 1)
while len(A) > 1:
    a, b = A[0::2], A[1::2]
    length = a.shape[1]
    # (1 + x a)(1 + x b) = 1 + x (a + b + x a b)
    new = np.zeros((len(a), 2 * length), dtype=np.int64)
    new[:, :length] = a + b
    new[:, 1:] += multiply(a, b)[:, :2 * length - 1]
    A = new % MOD

poly = np.concatenate([[1], A[0]])  # poly[m] = 最小の回数が m の並び方の数
print(int(poly[:K + 1][K % 2::2].sum() % MOD))
```

計算量：O(N log² N)

## 間違えやすいところ

- 回数が K より少なくても、**偶奇が違う**とできません。

## 覚えておきたいこと

並び方の「入れかえの回数」は、**(1 + ix) の積**で数えられる。
