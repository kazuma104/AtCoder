# ABC461 F - Total Product is N

[問題ページ](https://atcoder.jp/contests/abc461/tasks/abc461_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：約数だけを使う、違うものを選ぶナップサック**

## 問題の要約

要素が全部違う正の整数の列で、積が N になるものを良い数列といいます。全部の良い数列の「要素の合計」の合計を、998244353 で割った余りで求めてください。

- N ≤ 10^10

## 考え方

使える数は、N の約数だけです。10^10 以下の数の約数は、2304 個以下です。

まず順番を考えずに、「違う約数の**組**」を数え、k 個の組なら、並べ方の `k!` を掛けます。

### DP

- `ways[d][k]` = 積が d で、k 個の組の個数
- `total[d][k]` = その組全部の、要素の合計の合計

約数 e を1つずつ、使うか使わないか決めます。使うとき、積 d（d × e が N の約数）から、

```
ways[d e][k + 1] += ways[d][k]
total[d e][k + 1] += total[d][k] + e × ways[d][k]
```

要素が全部違うので、`1 × 2 × 3 × …` を考えると、個数は 14 個以下です。

(d, e) の組は、`d × e` が N の約数になるものだけなので、少ないです。numpy で、e ごとに、まとめて計算します。

## 小さい例で確認

入力
```text
6
```

出力
```text
66
```

{6}, {1,6}, {2,3}, {1,2,3} で、6 + 2×7 + 2×5 + 6×6 = 66 です。

## コード

```python
import numpy as np

MOD = 998244353
N = int(input())
divisors = []
i = 1
while i * i <= N:
    if N % i == 0:
        divisors.append(i)
        if i * i < N:
            divisors.append(N // i)
    i += 1
D = np.array(sorted(divisors), dtype=np.int64)
LIMIT = 16
ways = np.zeros((len(D), LIMIT), dtype=np.int64)
total = np.zeros((len(D), LIMIT), dtype=np.int64)
ways[0, 0] = 1
for e in D.tolist():
    start = np.flatnonzero((N // e) % D == 0)  # d × e が N の約数になる d
    goal = np.searchsorted(D, D[start] * e)
    w, t = ways[start, :-1], total[start, :-1]
    ways[goal, 1:] = (ways[goal, 1:] + w) % MOD
    total[goal, 1:] = (total[goal, 1:] + t + e % MOD * w) % MOD
ans = 0
fact = 1
for k in range(1, LIMIT):
    fact = fact * k % MOD
    ans += fact * int(total[-1, k])
print(ans % MOD)
```

計算量：O(√N + 約数の個数²)

## 間違えやすいところ

- 1 も使えます。1 を入れても積は変わらないので、忘れやすいです。

## 覚えておきたいこと

「積が N」の問題は、**状態は約数だけ**。違うものを選ぶ列は、組を数えてから k! を掛ける。
