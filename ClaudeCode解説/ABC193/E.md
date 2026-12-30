# ABC193 E - Oversleeping

[問題ページ](https://atcoder.jp/contests/abc193/tasks/abc193_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：中国剰余定理**

## 問題の要約

電車は `2X + 2Y` 秒ごと、高橋くんは `P + Q` 秒ごとに同じことを繰り返します。電車が街 B にいて、高橋くんが起きている、最も早い時刻を求めてください。

- X, P ≤ 10^9、Y, Q ≤ 500

## 考え方

時刻 t の条件は、余りで書けます。

- t を `2X + 2Y` で割った余りが、X 〜 X+Y−1 のどれか（最大500通り）
- t を `P + Q` で割った余りが、P 〜 P+Q−1 のどれか（最大500通り）

余りの組は最大で `500 × 500` = 25万通りなので、全部について「2つの余りの条件を満たす最小の t」を求めます。

### 2つの余りから t を求める

`t = a + m1 × k` と書いて、もう1つの条件に入れると、

```
m1 × k ≡ b − a (mod m2)
```

g = m1 と m2 の最大公約数とすると、b − a が g の倍数でなければ無理です。そうなら、g で割って逆元を掛ければ、最小の k が分かります。

逆元は a と b に関係ないので、1回だけ計算すれば十分です。

## 小さい例で確認

入力
```text
2
2 1 3 1
1 1 1 1
```

出力
```text
infinity
1
```

2個目は、時刻1に電車が街 B に着き、高橋くんも起きています。

## コード

```python
from math import gcd

for _ in range(int(input())):
    X, Y, P, Q = map(int, input().split())
    m1 = 2 * (X + Y)
    m2 = P + Q
    g = gcd(m1, m2)
    m = m2 // g
    inverse = pow(m1 // g, -1, m)
    best = float("inf")
    for a in range(X, X + Y):
        for b in range(P, P + Q):
            if (b - a) % g == 0:
                k = (b - a) // g * inverse % m
                best = min(best, a + m1 * k)
    print("infinity" if best == float("inf") else best)
```

計算量：1つにつき O(YQ)

## 間違えやすいところ

- 時刻を1秒ずつ調べると、答えがとても大きくなることがあり間に合いません。

## 覚えておきたいこと

周期が2つある問題は、**余りの条件**にして中国剰余定理を使う。
