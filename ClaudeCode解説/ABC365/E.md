# ABC365 E - Xor Sigma Problem

[問題ページ](https://atcoder.jp/contests/abc365/tasks/abc365_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ビットごとに、累積 XOR の違う組を数える**

## 問題の要約

数列 A の、長さ 2 以上の全部の区間について、XOR を求めて合計してください。

- N ≤ 2×10^5、A_i ≤ 10^8

## 考え方

先頭からの XOR を `X_0 = 0, X_1, X_2, …` とすると、区間の XOR は `X_{i−1} XOR X_j` です。

ビットごとに別々に考えます。k 番目のビットが 1 になるのは、`X_{i−1}` と `X_j` の**ビットが違う**ときです。だから、X_0 〜 X_N の中で、ビットが 0 のものの個数 × 1 のものの個数が、1 になる区間の数で、`2^k` を掛けて足します。

これには長さ 1 の区間も入っているので、最後に `Σ A_i` を引きます。

## 小さい例で確認

入力
```text
3
1 3 2
```

出力
```text
3
```

1^3 = 2、3^2 = 1、1^3^2 = 0 で、合計 3 です。

## コード

```python
from itertools import accumulate
from operator import xor

N = int(input())
A = list(map(int, input().split()))
X = [0] + list(accumulate(A, xor))
ans = -sum(A)
for k in range(27):
    ones = sum(x >> k & 1 for x in X)
    ans += ones * (N + 1 - ones) << k
print(ans)
```

計算量：O(27 N)

## 間違えやすいところ

- 長さ 1 の区間は、合計に入りません。

## 覚えておきたいこと

XOR の合計は、**ビットごとに、違う組の個数**を数える。
