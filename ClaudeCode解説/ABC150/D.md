# ABC150 D - Semi Common Multiple

[問題ページ](https://atcoder.jp/contests/abc150/tasks/abc150_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：半分にして最小公倍数**

## 問題の要約

偶数の列 A があります。全部の a_k について `X = a_k × (p + 0.5)`（p は 0 以上の整数）と書ける X を数えます。M 以下で何個ありますか。

- N ≤ 10^5、M ≤ 10^9

## 考え方

`a × (p + 0.5) = (a÷2) × (2p + 1)` です。`b = a ÷ 2` とすると、X は **b の奇数倍**です。

全部の b の倍数なので、X は最小公倍数 L の倍数です。`X = L × t` とすると、`X ÷ b = (L÷b) × t` が奇数でなければいけないので、

- `L ÷ b` が全部奇数であること。1つでも偶数なら 0 個
- t も奇数であること

M 以下で、`L × 奇数` の個数は `(M÷L + 1) ÷ 2` です。

## 小さい例で確認

入力
```text
2 50
6 10
```

出力
```text
2
```

b は 3, 5 で L = 15。15 と 45 の2個です。

## コード

```python
from math import gcd

N, M = map(int, input().split())
B = [int(a) // 2 for a in input().split()]

L = 1
for b in B:
    L = L * b // gcd(L, b)
    if L > M:  # これ以上大きくなると答えは 0
        break

if L > M or any(L // b % 2 == 0 for b in B):
    print(0)
else:
    print((M // L + 1) // 2)
```

計算量：O(N log M)

## 間違えやすいところ

- L は途中でとても大きくなります。M を超えたら止めれば、計算が重くなりません。

## 覚えておきたいこと

0.5 の付いた式は、**2倍して整数の式**に直す。
