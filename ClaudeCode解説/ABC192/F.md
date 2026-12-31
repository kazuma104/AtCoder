# ABC192 F - Potion

[問題ページ](https://atcoder.jp/contests/abc192/tasks/abc192_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数を決めて、余りごとの最大**

## 問題の要約

N 種類の素材から1つ以上を選んで合成します。k 個選ぶと、魔力は最初が合計で、時間が1たつごとに k 増えます。ちょうど X になる最も早い時刻を求めてください。

- N ≤ 100、A_i ≤ 10^7、X ≥ 10^9

## 考え方

選ぶ個数 k を決めます。合計を S とすると、時刻は `(X − S) ÷ k` です。

- X − S が k で割り切れる → S を k で割った余りが、X の余りと同じ
- 早くするには、S をできるだけ大きくする

だから、k ごとに「k 個選んで、合計の余りが `X mod k` になるもののうち、最大の合計」を求めます。

`dp[選んだ個数][合計を k で割った余り]` = 合計の最大

k は 1〜N、それぞれ `N × k × k` 回の計算で、全部で約3300万回です。numpy で余りの部分をまとめて計算します。

## 小さい例で確認

入力
```text
2 1000000000
3 4
```

出力
```text
999999996
```

k = 1 は 4 を選んで 999999996。k = 2 は 7 で奇数なので割り切れません。答えは 999999996 です。

## コード

```python
import numpy as np

N, X = map(int, input().split())
A = list(map(int, input().split()))
MINUS = -10**12
best = 10**19
for k in range(1, N + 1):
    dp = np.full((k + 1, k), MINUS, dtype=np.int64)
    dp[0, 0] = 0
    for a in A:
        # 余り r に a を足すと、余りは (r + a) % k に移る
        moved = np.roll(dp[:-1], a % k, axis=1) + a
        dp[1:] = np.maximum(dp[1:], moved)
    total = int(dp[k, X % k])
    if total > 0:
        best = min(best, (X - total) // k)
print(best)
```

計算量：O(N⁴)（numpy でまとめて計算）

## 間違えやすいところ

- k を決めずに DP をすると、何で割った余りを覚えればよいか分かりません。

## 覚えておきたいこと

割り算が出てくる問題は、**個数を先に決めて**余りごとの DP。
