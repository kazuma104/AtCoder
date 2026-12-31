# ABC475 D - Alphametic Prime

[問題ページ](https://atcoder.jp/contests/abc475/tasks/abc475_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素数を全部作り、文字の同じ・違うをくらべる**

## 問題の要約

英小文字の文字列 S（7 文字以下）があります。S と同じ長さの素数で、「同じ文字の場所は同じ数字、違う文字の場所は違う数字」になっているものを1つ求めてください（なければ −1）。

## 考え方

7 桁以下の素数は、**エラトステネスのふるい**で全部求められます（約 66 万個）。

長さが同じ素数について、場所 i と j の全部の組で、

```
（S_i と S_j が同じか） = （数字 i と数字 j が同じか）
```

を調べます。numpy を使えば、全部の素数をまとめて調べられます。合わないものを取り除いていき、最後に残ったものを1つ出力します。

## 小さい例で確認

入力
```text
aa
```

出力
```text
11
```

2 桁で、同じ数字が並ぶ素数は 11 だけです。

## コード

```python
import numpy as np

S = input()
n = len(S)
top = 10**n
sieve = np.ones(top, dtype=bool)
sieve[:2] = False
i = 2
while i * i < top:
    if sieve[i]:
        sieve[i * i::i] = False
    i += 1
primes = np.flatnonzero(sieve)
primes = primes[primes >= 10 ** (n - 1)]
digits = [primes // 10 ** (n - 1 - i) % 10 for i in range(n)]
ok = np.ones(len(primes), dtype=bool)
for i in range(n):
    for j in range(i):
        ok &= (digits[i] == digits[j]) == (S[i] == S[j])
primes = primes[ok]
print(primes[0] if len(primes) else -1)
```

計算量：O(10^7 log log 10^7)

## 間違えやすいところ

- 違う文字は、違う数字でなければなりません。

## 覚えておきたいこと

候補が 10^7 以下なら、**全部作って条件で絞る**。
