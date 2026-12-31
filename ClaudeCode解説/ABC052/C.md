# ABC052 C - Factors of Factorial

[問題ページ](https://atcoder.jp/contests/abc052/tasks/arc067_a) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素因数分解**

## 問題の要約

N! の約数の個数を、10^9+7 で割った余りを求めてください。

- N ≤ 1000

## 考え方

### 約数の個数の公式

`2^a × 3^b × 5^c × ...` の約数の個数は、次のとおりです。

```
(a+1) × (b+1) × (c+1) × ...
```

それぞれの素数を、0回からその回数まで、何回使うかを選べるからです。

### N! の素因数

N! は 1×2×...×N なので、2 から N までのそれぞれの数を素因数分解し、素数ごとの回数を全部足せば求まります。N! そのものを計算する必要はありません。

## 小さい例で確認

入力
```text
4
```

出力
```text
8
```

4! = 24 = 2³ × 3¹ なので、(3+1)×(1+1) = 8 個です。

## コード

```python
from collections import Counter

N = int(input())
MOD = 10**9 + 7

times = Counter()  # times[p] = N! に素数 p が何回入っているか
for x in range(2, N + 1):
    p = 2
    while p * p <= x:
        while x % p == 0:
            times[p] += 1
            x //= p
        p += 1
    if x > 1:
        times[x] += 1

ans = 1
for t in times.values():
    ans = ans * (t + 1) % MOD
print(ans)
```

計算量：O(N√N)

## 間違えやすいところ

- 最後に残った x が1より大きければ、それも素数です。忘れないようにします。

## 覚えておきたいこと

約数の個数は**素因数の回数 + 1 の掛け算**。
