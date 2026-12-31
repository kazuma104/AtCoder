# ABC284 D - Happy New Year 2023

[問題ページ](https://atcoder.jp/contests/abc284/tasks/abc284_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい方の素数を探す**

## 問題の要約

`N = p² × q`（p, q は違う素数）と表せる N が与えられます。p と q を求めてください。

- N ≤ 9×10^18、T ≤ 10

## 考え方

p と q のうち小さい方は、`p² q ≤ 9×10^18` なので、**約 208 万以下**です（もし両方ともそれより大きいと、積が N を超える）。

だから、208 万までの素数で順に割ってみれば、必ずどちらかが見つかります。見つかった素数を x とします。

- N が x² で割り切れる → `p = x`、`q = N ÷ x²`
- そうでない → `q = x`、`p = √(N ÷ x)`

素数は**エラトステネスのふるい**で先に作っておき、numpy でまとめて割ります。

平方根は、大きい数だと小数の誤差が出るので、整数の `math.isqrt` を使います。

## 小さい例で確認

入力
```text
1
2023
```

出力
```text
17 7
```

17² × 7 = 2023 です。

## コード

```python
from math import isqrt
import numpy as np

LIMIT = 2100000
sieve = np.ones(LIMIT, dtype=bool)
sieve[:2] = False
for i in range(2, isqrt(LIMIT) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
primes = np.nonzero(sieve)[0]

for _ in range(int(input())):
    N = int(input())
    x = int(primes[np.argmax(N % primes == 0)])  # 割り切れる最小の素数
    if N % (x * x) == 0:
        print(x, N // (x * x))
    else:
        print(isqrt(N // x), x)
```

計算量：O(L log log L + T × 素数の個数)（L は約 N の3乗根）

## 間違えやすいところ

- `√N` まで調べると、30億回になって間に合いません。

## 覚えておきたいこと

積の形が分かっているなら、**一番小さい約数の上限**を考える。
