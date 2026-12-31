# ABC349 F - Subsequence LCM

[問題ページ](https://atcoder.jp/contests/abc349/tasks/abc349_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素因数ごとに「足りているか」をビットにする**

## 問題の要約

数列 A から1つ以上選んで、最小公倍数がちょうど M になる選び方は何通りですか（998244353 で割った余り）。

- N ≤ 2×10^5、M, A_i ≤ 10^16

## 考え方

M の約数でない A_i は使えません。

M を素因数分解して `M = p_1^{e_1} × p_2^{e_2} × …` とします。最小公倍数が M になるには、それぞれの i について、`p_i^{e_i}` で割り切れる A が1つ以上必要です。

そこで、A_j ごとに、「`p_i^{e_i}` で割り切れるか」を、素因数の数だけの**ビット**で表します。素因数の種類は多くても13個（最初の14個の素数の積は 10^16 をこえる）なので、ビットの種類は `2^13` = 8192 以下です。

選んだものの OR が、全部 1 になる選び方を数えます。

### 包除原理

`sub[S]` = ビットが S に含まれる（S 以外のビットが全部 0 の）A の個数とします。その中から選ぶ方法は `2^{sub[S]}` 通りで、OR は S に含まれます。だから、

```
答え = Σ_S (−1)^{（全体の個数） − |S|} × 2^{sub[S]}
```

です。M = 1 のときは、素因数がないので、空の選び方の1通りを引きます。

### 素因数分解

M は 10^16 まであるので、`√M` = 10^8 まで割って試すのは時間がかかります。numpy で、10^8 までの数をかたまりに分けて、割り切れるものをまとめて探します。または、**ポラードのロー法**という速い方法を使います。ここではポラードのロー法を使います。

## 小さい例で確認

入力
```text
4 6
2 3 4 6
```

出力
```text
5
```

{2,3}, {6}, {2,6}, {3,6}, {2,3,6} です。

## コード

```python
import sys
from math import gcd


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def find_factor(n):  # ポラードのロー法
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        x = y = 2
        product, count = 1, 0
        while True:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            if x == y:
                break
            product = product * (x - y) % n
            count += 1
            if product == 0:
                g = gcd(x - y, n)
                if g > 1:
                    return g
                break
            if count % 100 == 0:
                g = gcd(product, n)
                if g > 1:
                    return g
        g = gcd(product, n)
        if 1 < g < n:
            return g
        c += 1


def factorize(n):
    result = []
    stack = [n]
    while stack:
        n = stack.pop()
        if n == 1:
            continue
        if is_prime(n):
            result.append(n)
        else:
            d = find_factor(n)
            stack += [d, n // d]
    return result


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    MOD = 998244353
    primes = factorize(M)
    powers = [p ** primes.count(p) for p in set(primes)]
    K = len(powers)
    sub = [0] * (1 << K)
    for a in data[2:]:
        if M % a == 0:
            s = 0
            for i, q in enumerate(powers):
                if a % q == 0:
                    s |= 1 << i
            sub[s] += 1
    for i in range(K):  # 部分集合の合計にする
        for s in range(1 << K):
            if s >> i & 1:
                sub[s] += sub[s ^ 1 << i]
    ans = 0
    for s in range(1 << K):
        sign = -1 if (K - bin(s).count("1")) % 2 else 1
        ans += sign * pow(2, sub[s], MOD)
    if M == 1:
        ans -= 1  # 1 つも選ばない場合
    print(ans % MOD)


main()
```

計算量：O(M^(1/4) + N K + 2^K K)

## 間違えやすいところ

- `p` で割り切れるだけでは足りません。M と同じ回数 `p^e` で割り切れる必要があります。

## 覚えておきたいこと

「最小公倍数がちょうど M」は、**素因数ごとの条件をビットにして包除原理**。
