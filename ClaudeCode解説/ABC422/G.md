# ABC422 G - Balls and Boxes

[問題ページ](https://atcoder.jp/contests/abc422/tasks/abc422_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区別しないなら足し算の DP、区別するならたたみ込み**

## 問題の要約

N 個のボールを3つの箱に入れます。箱 1, 2, 3 の個数は、それぞれ A, B, C の倍数です。ボールを区別しない場合と、区別する場合の、入れ方の個数を 998244353 で割った余りで求めてください。

- N, A, B, C ≤ 3×10^5

## 考え方

### 問題 1（区別しない）

箱に入れる個数だけで決まります。`f[n]` = 今までの箱に、合計 n 個を入れる方法の個数、とします。最初の箱だけなら、A の倍数で 1 です。

箱を1つ増やすときは、「その箱が 0 個」か「すでに B 個以上あって、B 個増やした」と考えて、小さい n から順に `f[n] += f[n − B]` とします。これは、コインの種類を増やす問題と同じです。

### 問題 2（区別する）

個数が a, b, c のとき、どのボールをどの箱に入れるかは `N! ÷ (a! b! c!)` 通りです。だから、

```
N! × Σ_{a+b+c = N} (1/a!)(1/b!)(1/c!)     （a, b, c はそれぞれ A, B, C の倍数）
```

最初の2つの箱の `Σ_{a + b = m} 1/(a! b!)` は**たたみ込み**なので、**FFT** で全部の m について求めます。3つ目は、`c = N − m` が C の倍数のものだけを足します。

## 小さい例で確認

入力
```text
5 1 2 3
```

出力
```text
5
36
```

区別しないとき、(5,0,0), (3,2,0), (1,4,0), (2,0,3), (0,2,3) の5通りです。

## コード

```python
import numpy as np

MOD = 998244353


def multiply(a, b):  # 15 ビットずつに分けて、誤差の出ない FFT
    n = len(a) + len(b) - 1
    size = 1 << n.bit_length()
    a1, a0 = np.fft.rfft(a >> 15, size), np.fft.rfft(a & 32767, size)
    b1, b0 = np.fft.rfft(b >> 15, size), np.fft.rfft(b & 32767, size)

    def back(x):
        return np.rint(np.fft.irfft(x, size)[:n]).astype(np.int64) % MOD

    high = back(a1 * b1)
    middle = back(a1 * b0 + a0 * b1)
    low = back(a0 * b0)
    return ((high << 15) % MOD * (1 << 15) + (middle << 15) + low) % MOD


N, A, B, C = map(int, input().split())
f = [0] * (N + 1)
for n in range(0, N + 1, A):
    f[n] = 1
for step in (B, C):
    for n in range(step, N + 1):
        f[n] = (f[n] + f[n - step]) % MOD
print(f[N])

inv = [1] * (N + 1)
fact = 1
for i in range(1, N + 1):
    fact = fact * i % MOD
inv[N] = pow(fact, -1, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
inv = np.array(inv, dtype=np.int64)


def box(step):  # step の倍数の所だけ 1/i! を残す
    a = np.zeros(N + 1, dtype=np.int64)
    a[::step] = inv[::step]
    return a


two = multiply(box(A), box(B))[:N + 1]
total = int((two * box(C)[::-1] % MOD).sum()) % MOD
print(total * fact % MOD)
```

計算量：O(N log N)

## 間違えやすいところ

- 問題 1 で、大きい n から順に足すと、同じ箱に1回しか加えられません。

## 覚えておきたいこと

箱に入れる問題は、**区別しないなら足し算の DP、区別するなら 1/n! のたたみ込み**。
