# ABC445 E - Many LCMs

[問題ページ](https://atcoder.jp/contests/abc445/tasks/abc445_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素数ごとに、指数の1番目と2番目**

## 問題の要約

数列 A から1つだけ除いた、残りの最小公倍数を、除くものごとに、998244353 で割った余りで求めてください（N の合計は 2×10^5 以下）。

- A_i ≤ 10^7

## 考え方

最小公倍数は、素数ごとに、**指数の最大**を取ったものの積です。

A_k を除いたとき、素数 p の指数が変わるのは、「A_k だけが p の指数の最大を持っている」ときだけです。そのときは、**2番目に大きい指数**になります。

だから、素数ごとに、指数の1番目 e1（だれのものか）と2番目 e2 を覚えておきます。全体の最小公倍数 L を先に計算し、A_k の答えは、

```
L ÷ Π p^{e1 − e2}   （A_k だけが最大を持っている素数 p について）
```

です。割り算は、998244353 での逆元を使います（p は 998244353 より小さいので使えます）。

素因数分解は、「それぞれの数を割り切る、一番小さい素数」の表を 10^7 まで作っておけば、すぐにできます。

## 小さい例で確認

入力
```text
1
3
4 6 9
```

出力
```text
18 36 12
```

2 の指数は 2, 1, 0、3 の指数は 0, 1, 2 です。

## コード

```python
import sys
import numpy as np


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    T = data[0]
    top = max(data[1:]) + 1
    small = np.zeros(top, dtype=np.int32)  # 一番小さい素因数（素数は 0）
    for p in range(2, int(top**0.5) + 1):
        if small[p] == 0:
            part = small[p * p::p]
            part[part == 0] = p
    q = 1
    for _ in range(T):
        N = data[q]
        A = data[q + 1:q + 1 + N]
        q += 1 + N
        first = {}  # 素数 -> (1 番目の指数, だれのものか, 2 番目の指数)
        for k, a in enumerate(A):
            while a > 1:
                p = int(small[a]) or a
                e = 0
                while a % p == 0:
                    a //= p
                    e += 1
                if p not in first:
                    first[p] = (e, k, 0)
                else:
                    e1, who, e2 = first[p]
                    if e > e1:
                        first[p] = (e, k, e1)
                    elif e > e2:
                        first[p] = (e1, who, e)
        lcm = 1
        cut = [1] * N
        for p, (e1, who, e2) in first.items():
            lcm = lcm * p**e1 % MOD
            if e1 > e2:
                cut[who] = cut[who] * p ** (e1 - e2) % MOD
        print(*[lcm if c == 1 else lcm * pow(c, -1, MOD) % MOD for c in cut])


main()
```

計算量：O(最大の A log log + N log A)

## 間違えやすいところ

- 余りをとった後の数を、普通の割り算で割ってはいけません。

## 覚えておきたいこと

「1つだけ除いた最大」は、**1番目と2番目**を覚える。最小公倍数は、素数ごとの指数の最大。
