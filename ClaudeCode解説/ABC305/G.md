# ABC305 G - Banned Substrings

[問題ページ](https://atcoder.jp/contests/abc305/tasks/abc305_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の5文字を状態にして、行列を累乗する**

## 問題の要約

a と b だけの、長さ N の文字列のうち、与えられた M 個の文字列（長さ6以下）のどれも、続いた部分として含まないものは何通りですか（998244353 で割った余り）。

- N ≤ 10^18、M ≤ 126

## 考え方

次の文字を付けたとき、だめな文字列ができるかどうかは、**最後の5文字**と新しい文字を見れば分かります（だめな文字列は6文字以下）。

だから、最後の5文字（まだ5文字ないときは、全部）を状態にします。状態は、長さ 0〜5 の文字列で `1 + 2 + 4 + … + 32` = 63 個です。

状態 s に文字 c を付けて、`s + c` の終わりがだめな文字列になっていなければ、「`s + c` の最後の5文字」の状態へ移れます。

これを N 回行います。N が大きいので、移り方を**行列**で表して、累乗します。63×63 の行列を約120回掛けるだけです。

## 小さい例で確認

入力
```text
4 3
aa
bbb
bab
```

出力
```text
1
```

abba だけです。

## コード

```python
import numpy as np

MOD = 998244353
N, M = map(int, input().split())
bad = [input() for _ in range(M)]
states = [""]
for s in states:
    if len(s) < 5:
        states += [s + "a", s + "b"]
index = {s: i for i, s in enumerate(states)}
size = len(states)
A = np.zeros((size, size), dtype=np.int64)
for s in states:
    for c in "ab":
        t = s + c
        if not any(t.endswith(b) for b in bad):
            A[index[s], index[t[-5:]]] += 1


def multiply(X, Y):  # あふれないように、X を 15 ビットずつに分ける
    high = (X >> 15) @ Y % MOD
    return (high * 32768 + (X & 32767) @ Y) % MOD


v = np.zeros((1, size), dtype=np.int64)
v[0, 0] = 1
while N > 0:
    if N & 1:
        v = multiply(v, A)
    A = multiply(A, A)
    N >>= 1
print(int(v.sum() % MOD))
```

計算量：O(63³ log N)

## 間違えやすいところ

- 最初の方は5文字ないので、短い文字列も状態に入れます。

## 覚えておきたいこと

「含んではいけない文字列」は、**最後の数文字を状態**にする。長さが大きければ行列の累乗。
