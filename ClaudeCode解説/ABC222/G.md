# ABC222 G - 222

[問題ページ](https://atcoder.jp/contests/abc222/tasks/abc222_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：位数を求める**

## 問題の要約

2, 22, 222, ... という列に、初めて K の倍数が出てくるのは何番目ですか（なければ −1）。T 個答えてください。

- T ≤ 200、K ≤ 10^8

## 考え方

### 式にする

i 番目の数は `2 × (10^i − 1) ÷ 9` です。

- K が偶数 → 2 で割って K' = K ÷ 2 とし、`(10^i − 1) ÷ 9` が K' の倍数になればよい
- K が奇数 → 2 は関係ないので、K' = K

つまり、`10^i − 1` が **9K'** の倍数、すなわち

```
10^i ≡ 1 (mod 9K')
```

となる最小の i を求めます。

### 位数

10 と 9K' が互いに素でなければ、1 になることはないので −1 です。

互いに素なら、最小の i（10 の**位数**）は、φ(9K')（1〜9K' で互いに素な数の個数）の**約数**だと知られています。そこで、φ から始めて、素因数で割れるだけ割っていきます。「割っても 10 の累乗が 1 のまま」なら、割り続けます。

## 小さい例で確認

入力
```text
2
7
5
```

出力
```text
6
-1
```

222222 = 7 × 31746 です。5 の倍数は、最後の桁が2なので出てきません。

## コード

```python
from math import gcd


def prime_factors(n):
    primes = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            primes.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        primes.append(n)
    return primes


for _ in range(int(input())):
    K = int(input())
    if K % 2 == 0:
        K //= 2
    m = 9 * K
    if gcd(10, m) != 1:
        print(-1)
        continue
    phi = m
    for p in prime_factors(m):
        phi = phi // p * (p - 1)
    order = phi
    for p in prime_factors(phi):
        while order % p == 0 and pow(10, order // p, m) == 1:
            order //= p
    print(order)
```

計算量：1つにつき O(√K)

## 間違えやすいところ

- 9 で割る式なので、K そのものではなく 9K' で考えます。

## 覚えておきたいこと

「何乗すると 1 に戻るか」（位数）は、**φ の約数**から探す。
