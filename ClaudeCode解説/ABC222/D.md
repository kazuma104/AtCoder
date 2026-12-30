# ABC222 D - Between Two Arrays

[問題ページ](https://atcoder.jp/contests/abc222/tasks/abc222_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和を使うDP**

## 問題の要約

広義単調増加の列 A, B があります。`A_i ≤ C_i ≤ B_i` で、C も広義単調増加になるものは何通りですか（998244353 で割った余り）。

- N, 値 ≤ 3000

## 考え方

`dp[v]` = 「i 番目までを決めて、C_i = v とする方法の数」とします。

次の値を v とするとき、その前の値は v 以下なら何でもよいので、`dp[0] + ... + dp[v]` 通りです。これは**累積和**で一度に計算できます。

範囲（A_i 〜 B_i）の外は 0 にします。

## 小さい例で確認

入力
```text
2
1 1
2 3
```

出力
```text
5
```

(1,1), (1,2), (1,3), (2,2), (2,3) の5通りです。

## コード

```python
from itertools import accumulate

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
MOD = 998244353
MAX = 3001
dp = [1] + [0] * (MAX - 1)  # 最初は 0 から始まると考える
for a, b in zip(A, B):
    total = list(accumulate(dp))
    dp = [0] * MAX
    for v in range(a, b + 1):
        dp[v] = total[v] % MOD
print(sum(dp) % MOD)
```

計算量：O(N × 値の最大)

## 間違えやすいところ

- 毎回、前の値を全部足すと、270億回になります。

## 覚えておきたいこと

「前より大きい」条件の DP は、**累積和**で速くなる。
