# ABC009 D - 漸化式

[問題ページ](https://atcoder.jp/contests/abc009/tasks/abc009_4) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行列累乗**

## 問題の要約

数列 A の最初の K 項と、係数 C が与えられます。次の項は、直前の K 項と C をそれぞれ AND し、すべて XOR したものです。A_M を求めてください。

- K ≤ 100、M ≤ 10^9

## 考え方

### 普通の漸化式と同じ形

式の「掛け算」を AND に、「足し算」を XOR に置き換えただけの形をしています。

```
普通:  A[n] = C1 × A[n-1] + C2 × A[n-2] + ...
今回:  A[n] = (C1 & A[n-1]) ^ (C2 & A[n-2]) ^ ...
```

AND と XOR でも `a & (b ^ c) = (a & b) ^ (a & c)` という分配の法則が成り立ちます。だから、普通の漸化式で使う**行列累乗**がそのまま使えます。

### 行列で「1つ進める」

直前の K 項を縦に並べたものに、次の行列を掛けると1項進みます（K = 3 の例）。

```
| A[n]   |   | C1 C2 C3 |   | A[n-1] |
| A[n-1] | = | 1  0  0  | × | A[n-2] |
| A[n-2] |   | 0  1  0  |   | A[n-3] |
```

ここでの「1」は、AND しても値が変わらない数、つまり**全部のビットが 1** の数 `2^32 − 1` です。

### 繰り返し二乗法

M−K 回掛ける代わりに、行列を2乗していくと 1, 2, 4, 8, ... 回分がすぐ作れます。M−K を2進数で見て必要な分だけ掛ければ、約30回で済みます。

## 小さい例で確認

入力
```text
2 4
6 5
7 3
```

出力
```text
6
```

A3 = (7 AND 5) XOR (3 AND 6) = 5 XOR 2 = 7。A4 = (7 AND 7) XOR (3 AND 5) = 7 XOR 1 = 6 です。

## コード

```python
import numpy as np


def multiply(X, Y):
    # 掛け算を AND、足し算を XOR にした行列の積
    result = np.zeros((X.shape[0], Y.shape[1]), dtype=np.uint32)
    for i in range(X.shape[0]):
        result[i] = np.bitwise_xor.reduce(X[i][:, None] & Y, axis=0)
    return result


K, M = map(int, input().split())
A = list(map(int, input().split()))
C = list(map(int, input().split()))

if M <= K:
    print(A[M - 1])
else:
    ONE = 2**32 - 1  # AND しても値が変わらない数
    step = np.zeros((K, K), dtype=np.uint32)  # 1項進める行列
    step[0] = np.array(C, dtype=np.uint32)
    for i in range(1, K):
        step[i, i - 1] = ONE

    # 新しい項が上に来るように縦に並べる
    vector = np.array(A[::-1], dtype=np.uint32).reshape(K, 1)

    times = M - K
    while times > 0:
        if times & 1:
            vector = multiply(step, vector)
        step = multiply(step, step)
        times >>= 1
    print(int(vector[0, 0]))
```

計算量：O(K³ log M)

## 間違えやすいところ

- 単位元は `1` ではなく `2^32 − 1` です。`1` だと一番下のビットしか残りません。
- C1 は**直前**の項に対応します。A を並べる順番に注意します。
- 純粋な Python の三重ループでは重いので、NumPy を使っています。

## 覚えておきたいこと

足し算と掛け算の代わりになる演算でも、分配法則が成り立てば**行列累乗**が使える。
