# ABC383 D - 9 Divisors

[問題ページ](https://atcoder.jp/contests/abc383/tasks/abc383_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：約数が 9 個になる形は2つだけ**

## 問題の要約

N 以下の正の整数のうち、約数をちょうど 9 個持つものは何個ですか。

- N ≤ 4×10^12

## 考え方

`p^a × q^b × …` の約数は `(a+1)(b+1)…` 個です。9 = 9 = 3×3 なので、約数が 9 個の数は、

- `p^8`
- `p² × q²`（p < q）

の2つの形だけです（p, q は素数）。

2つ目は `pq ≤ √N` と同じです。√N ≤ 2×10^6 なので、素数を**エラトステネスのふるい**で全部求められます。

p を小さい方から決めて、`p < q ≤ √N ÷ p` となる素数 q の個数を、「n 以下の素数の個数」の表から求めます。

## 小さい例で確認

入力
```text
200
```

出力
```text
3
```

36 = 2²3²、100 = 2²5²、196 = 2²7² です。

## コード

```python
from math import isqrt

N = int(input())
M = isqrt(N)
sieve = bytearray([1]) * (M + 1)
sieve[:2] = b"\0\0"[:M + 1]
for p in range(2, isqrt(M) + 1):
    if sieve[p]:
        sieve[p * p::p] = bytes(len(range(p * p, M + 1, p)))
count = [0] * (M + 1)  # n 以下の素数の個数
c = 0
for i in range(M + 1):
    c += sieve[i]
    count[i] = c
ans = 0
for p in range(2, isqrt(M) + 1):
    if sieve[p]:
        ans += count[M // p] - count[p]
        if p**8 <= N:
            ans += 1
print(ans)
```

計算量：O(√N log log N)

## 間違えやすいところ

- `√N` は小数の計算を使わず、`isqrt` で正確に求めます。

## 覚えておきたいこと

約数の個数の条件は、**素因数分解の形**に直す。
