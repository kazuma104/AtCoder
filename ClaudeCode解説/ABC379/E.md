# ABC379 E - Sum of All Substrings

[問題ページ](https://atcoder.jp/contests/abc379/tasks/abc379_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁ごとの合計を求めて、最後に繰り上げる**

## 問題の要約

数字の文字列 S の、全部の連続する部分を整数と見て、合計してください。

- N ≤ 2×10^5

## 考え方

答えは20万桁くらいになるので、桁ごとに計算します。

S の i 文字目（1から数える）の数字 d_i が、`10^k` の位になるのは、右はしが `i + k` 文字目のときです。左はしは 1〜i の i 通りです。だから、`10^k` の位に足される数は、

```
c_k = Σ_{i ≤ N − k} i × d_i
```

で、先頭からの**累積和**そのものです。

これを下の位から順に見て、**繰り上がり**を計算します。`c_k + 繰り上がり` の一の位がその桁の数字で、残りが次の位への繰り上がりです。

## 小さい例で確認

入力
```text
3
379
```

出力
```text
514
```

3 + 37 + 379 + 7 + 79 + 9 = 514 です。

## コード

```python
from itertools import accumulate

N = int(input())
S = input()
prefix = list(accumulate(i * int(d) for i, d in enumerate(S, 1)))
digits = []
carry = 0
for x in reversed(prefix):  # 10^0 の位から
    carry += x
    digits.append(str(carry % 10))
    carry //= 10
while carry:
    digits.append(str(carry % 10))
    carry //= 10
print("".join(reversed(digits)))
```

計算量：O(N)

## 間違えやすいところ

- 大きな整数のまま足していくと、20万桁の足し算が20万回になって間に合いません。

## 覚えておきたいこと

とても長い数の計算は、**桁ごとの合計を求めてから、まとめて繰り上げる**。
