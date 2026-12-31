# ABC274 Ex - XOR Sum of Arrays

[問題ページ](https://atcoder.jp/contests/abc274/tasks/abc274_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：XORと相性の良いハッシュ**

## 問題の要約

数列 A について、「A の a〜b 番目と c〜d 番目を、1つずつ XOR した列」が、「e〜f 番目の列」より辞書順で真に小さいかを答えてください（質問は Q 個）。

- N ≤ 5×10^5、Q ≤ 5×10^4、A_i ≤ 10^18

## 考え方

辞書順をくらべるには、**最初に違う場所**が分かればよいです。

「最初の L 個が全部同じか」を、**ハッシュ**（列を1つの数にまとめたもの）で調べ、L を2倍ずつの長さで決めていきます。

### XOR と相性の良いハッシュ

普通のハッシュは足し算を使うので、XOR した列のハッシュが、元のハッシュから計算できません。そこで、足し算の代わりに **XOR** を使い、掛け算も「XOR に対して分配できる掛け算」（64ビットの数を、係数が 0 か 1 の多項式と見る掛け算）にします。すると、

```
(B と C を XOR した列のハッシュ) = (B のハッシュ) XOR (C のハッシュ)
```

が成り立ちます。だから、3つの区間のハッシュを全部 XOR して 0 なら、同じ列です。

### 準備

`H[k][i]` = i から始まる `2^k` 個の列のハッシュ、を全部作ります。

```
H[k][i] = H[k−1][i] × r^(2^(k−1)) XOR H[k−1][i + 2^(k−1)]
```

「決まった数を掛ける」計算は、8ビットずつの表を8個作っておけば、numpy で速くできます。

### 質問

大きい k から順に、`2^k` 個が全部同じなら、その分だけ進みます。最後に止まった場所の値をくらべます。全部同じだったら、長さをくらべます。

## 小さい例で確認

入力
```text
4 3
2 3 1 4
1 1 2 2 3 3
1 1 2 2 4 4
1 2 2 3 3 4
```

出力
```text
No
Yes
Yes
```

1つ目は 2^3 = 1 と 1 で同じなので No です。

## コード

```python
import sys
import random
import numpy as np


def multiply(a, b):  # 係数が 0 か 1 の多項式としての掛け算（64 ビットに収める）
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a >> 64:
            a ^= (1 << 64) | 27  # x^64 = x^4 + x^3 + x + 1
    return result


def make_table(r):  # r を掛けるための、8 ビットずつの表
    tables = []
    for block in range(8):
        table = [0] * 256
        for bit in range(8):
            x = multiply(r, 1 << (8 * block + bit))
            for i in range(1 << bit):
                table[1 << bit | i] = table[i] ^ x
        tables.append(np.array(table, dtype=np.uint64))
    return tables


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, Q = int(data[0]), int(data[1])
A = data[2:2 + N]
a, b, c, d, e, f = data[2 + N:].reshape(Q, 6).T
a, c, e = a - 1, c - 1, e - 1  # 0 から数える

r = random.getrandbits(64)
H = [A.astype(np.uint64)]
while 2 << (len(H) - 1) <= N:
    last = H[-1]
    half = 1 << (len(H) - 1)
    front = last[:-half]
    value = last[half:].copy()
    for block, table in enumerate(make_table(r)):
        value ^= table[((front >> np.uint64(8 * block)) & np.uint64(255)).astype(np.int64)]
    H.append(value)
    r = multiply(r, r)

length1, length2 = b - a, f - e
short = np.minimum(length1, length2)
p = np.zeros(Q, dtype=np.int64)  # 最初の p 個は同じ
for k in range(len(H) - 1, -1, -1):
    h = H[k]
    ok = np.nonzero(p + (1 << k) <= short)[0]
    q = p[ok]
    same = h[a[ok] + q] ^ h[c[ok] + q] == h[e[ok] + q]
    p[ok[same]] += 1 << k
end = p == short
q = np.where(end, 0, p)
smaller = (A[a + q] ^ A[c + q]) < A[e + q]
answer = np.where(end, length1 < length2, smaller)
print("\n".join(np.where(answer, "Yes", "No").tolist()))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 同じ長さの `2^k` を2回以上進むことはありません（大きい k で進めなかったから）。

## 覚えておきたいこと

XOR した列を扱うなら、**XOR だけでできたハッシュ**を使う。
