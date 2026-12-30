# ABC412 E - LCM Sequence

[問題ページ](https://atcoder.jp/contests/abc412/tasks/abc412_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素数の何乗かになっている数で、最小公倍数が変わる**

## 問題の要約

`A_n` = 1〜n の最小公倍数とします。`A_L, A_{L+1}, …, A_R` には、何種類の数がありますか。

- L, R ≤ 10^14、R − L ≤ 10^7

## 考え方

`A_n` が `A_{n−1}` から変わるのは、n が**素数のべき乗** `p^k` のときだけです。このとき、p の指数が1つ増えます。それ以外の n は、もっと小さいべき乗の積なので、もう入っています。

だから、答えは `1 + （L + 1 〜 R の中の、素数のべき乗の個数）` です。

- **素数**（k = 1）：R − L ≤ 10^7 なので、L + 1 〜 R だけの表を作って、**区間ふるい**をする。√R = 10^7 以下の素数で割れる数を消す
- **2乗以上**：10^7 以下の素数 p ごとに、`p², p³, …` が範囲に入るか調べる

## 小さい例で確認

入力
```text
4 12
```

出力
```text
6
```

5, 7, 8, 9, 11 で変わるので、1 + 5 = 6 です。

## コード

```python
from math import isqrt
import numpy as np

L, R = map(int, input().split())
top = isqrt(R) + 1
small = np.ones(top + 1, dtype=bool)
small[:2] = False
for p in range(2, isqrt(top) + 1):
    if small[p]:
        small[p * p::p] = False
primes = np.flatnonzero(small)
# 2 乗以上のべき乗
powers = primes[primes * primes <= R]
base = powers
now = powers * powers
count = 0
while len(now):
    count += int(np.count_nonzero(now > L))
    ok = now <= R // base  # もう 1 回掛けても R 以下
    base = base[ok]
    now = now[ok] * base
# 区間ふるい：table[i] は L + 1 + i
n = R - L
table = np.ones(n, dtype=bool)
starts = np.maximum(primes * primes, -(-(L + 1) // primes) * primes) - (L + 1)
ok = starts < n
for p, s in zip(primes[ok].tolist(), starts[ok].tolist()):
    table[s::p] = False
if L == 0:
    table[0] = False
print(1 + count + int(np.count_nonzero(table)))
```

計算量：O(√R log log R + (R − L) log log R)

## 間違えやすいところ

- 素数だけでなく、4, 8, 9 のような数でも、最小公倍数が変わります。

## 覚えておきたいこと

最小公倍数の列は、**素数のべき乗のところだけで変わる**。大きい数の範囲は、区間ふるい。
