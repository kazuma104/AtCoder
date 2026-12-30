# ABC300 D - AABCC

[問題ページ](https://atcoder.jp/contests/abc300/tasks/abc300_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい2つを決めて、最後の素数を数える**

## 問題の要約

素数 a < b < c を使って `a² × b × c²` と表せる、N 以下の整数はいくつありますか。

- N ≤ 10^12

## 考え方

素因数分解の仕方は1通りなので、(a, b, c) の組の個数を数えればよいです。

a と b を決めると、c は「b より大きく、`√(N ÷ (a² b))` 以下の素数」です。素数のリストの中で、その個数は**二分探索**ですぐに分かります。

`a² × b × b² < N` でなければ c がないので、b は `N^(1/3)` = 1万くらいまでです。だから、(a, b) の組は少なく、速く終わります。

c は多くても `√(10^12 ÷ 12)` = 約29万なので、そこまでの素数をふるいで求めておきます。

## 小さい例で確認

入力
```text
1000
```

出力
```text
3
```

2²×3×5² = 300、2²×3×7² = 588、2²×5×7² = 980 です。

## コード

```python
from bisect import bisect_right
from math import isqrt

LIMIT = 300000
sieve = [True] * LIMIT
primes = []
for p in range(2, LIMIT):
    if sieve[p]:
        primes.append(p)
        for x in range(p * p, LIMIT, p):
            sieve[x] = False

N = int(input())
ans = 0
for i, a in enumerate(primes):
    if a**5 > N:
        break
    for j in range(i + 1, len(primes)):
        b = primes[j]
        count = bisect_right(primes, isqrt(N // (a * a * b))) - (j + 1)
        if count <= 0:  # これより大きい b でも c はない
            break
        ans += count
print(ans)
```

計算量：O(素数の組の数 × log)

## 間違えやすいところ

- 平方根は `math.isqrt` を使い、誤差をなくします。

## 覚えておきたいこと

3つの数の組は、**2つを決めて、残りの個数を二分探索**で数える。
