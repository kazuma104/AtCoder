# ABC216 F - Max Sum Counting

[問題ページ](https://atcoder.jp/contests/abc216/tasks/abc216_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：Aの順に並べて部分和**

## 問題の要約

数列 A, B から番号の集合 S（空でない）を選びます。`A の最大 ≥ B の合計` となる S は何通りですか（998244353 で割った余り）。

- N, A_i, B_i ≤ 5000

## 考え方

A の最大が決まれば、B の合計の条件が決まります。そこで、番号を **A の小さい順**に並べ、「S の中で最後の（A が最大の）番号 i」を決めます。

i より前の番号からは、自由に選べます。条件は、`(前から選んだ B の合計) + B_i ≤ A_i` です。

`dp[s]` = 今までの番号から選んで、B の合計が s になる方法の数、とすると、番号 i については `dp[0] + ... + dp[A_i − B_i]` を答えに足します。その後、i を選ぶ場合を dp に加えます。

合計が 5000 を超えたら条件を満たせないので、dp は 5000 まで持てば十分です。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2
3 1
1 2
```

出力
```text
2
```

{1} は 3 ≥ 1、{1,2} は 3 ≥ 3 で良く、{2} は 1 < 2 でだめです。

## コード

```python
import numpy as np

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
MOD = 998244353
MAX = 5000

dp = np.zeros(MAX + 1, dtype=np.int64)
dp[0] = 1
ans = 0
for a, b in sorted(zip(A, B)):
    if a >= b:
        ans += int(dp[:a - b + 1].sum())
    new = dp.copy()
    new[b:] += dp[:MAX + 1 - b]
    dp = new % MOD
print(ans % MOD)
```

計算量：O(N × A の最大)

## 間違えやすいところ

- A が同じ番号が何個もあっても、並べた順で「最後の1つ」を決めれば、二重に数えません。

## 覚えておきたいこと

「最大」が条件に入るときは、**並べ替えて、最大のものを順に決める**。
