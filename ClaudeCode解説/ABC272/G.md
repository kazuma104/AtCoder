# ABC272 G - Yet Another mod M

[問題ページ](https://atcoder.jp/contests/abc272/tasks/abc272_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ランダムに2つ選ぶと、当たる確率が高い**

## 問題の要約

違う数の列 A があります。3以上の M を選んで、全部を M で割った余りにしたとき、同じ余りが**過半数**を占めるようにできますか。できる M を1つ答えてください（なければ −1）。

- N ≤ 5000、A_i ≤ 10^9

## 考え方

### M の候補を減らす

M で過半数が同じ余りになるなら、M の約数でも同じ余りになります。だから、M は「**3以上の素数**か **4**」だけを考えれば十分です。

### ランダムに2つ選ぶ

正しい M があれば、A の半分より多くが同じ余りのグループです。ランダムに2つ選ぶと、**約 1/4 以上の確率**で、両方ともこのグループに入ります。そのとき、M は**2つの差の約数**です。

だから、

1. ランダムに2つ選び、差を素因数分解する
2. 差の素因数（3以上）と、差が4で割り切れるなら4を、M の候補にする
3. それぞれの候補で、選んだ数と同じ余りのものが過半数かを調べる

を100回繰り返します。正しい M があるのに見つからない確率は、`(3/4)^100` くらいで、ほとんど 0 です。

## 小さい例で確認

入力
```text
3
1 4 10
```

出力
```text
3
```

3で割ると、全部余り1です。

## コード

```python
import random
import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)
sieve = np.ones(31700, dtype=bool)
sieve[:2] = False
for p in range(2, 179):
    if sieve[p]:
        sieve[p * p::p] = False
primes = np.nonzero(sieve)[0]


def find():
    checked = set()
    for _ in range(100):
        i, j = random.sample(range(N), 2)
        d = abs(int(A[i] - A[j]))
        candidates = [4] if d % 4 == 0 else []
        for p in primes[d % primes == 0].tolist():
            if p > 2:
                candidates.append(p)
            while d % p == 0:
                d //= p
        if d > 2:  # 残った大きな素数
            candidates.append(d)
        for m in candidates:
            r = int(A[i]) % m
            if (m, r) not in checked:
                checked.add((m, r))
                if 2 * np.count_nonzero(A % m == r) > N:
                    return m
    return -1


print(find())
```

計算量：O(試す回数 × (√(最大値) ÷ log + 約数の数 × N))

## 間違えやすいところ

- M = 2 は使えません。偶奇が同じだけのときは、4 で割った余りも調べます。

## 覚えておきたいこと

**過半数を占めるもの**があるなら、ランダムに選べばすぐに当たる。
