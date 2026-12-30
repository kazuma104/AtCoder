# ABC307 G - Approximate Equalization

[問題ページ](https://atcoder.jp/contests/abc307/tasks/abc307_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい方の値を何個使ったか**

## 問題の要約

数列 A で、隣同士の片方を1減らし、もう片方を1増やす操作を行い、全部の数の差を1以下にします。最小の操作回数を求めてください。

- N ≤ 5000

## 考え方

操作で合計は変わりません。合計を S とすると、最後は、

- `q = S ÷ N`（切り捨て）が `N − r` 個
- `q + 1` が r 個（r は余り）

になります。どの場所を q + 1 にするかを選びます。

### 決まった列にするための回数

最後の列を C とすると、場所 i と i+1 の間の操作の回数は、「最初の i 個の合計の差」`|（A の合計）−（C の合計）|` です。

### DP

最初の i 個で、`q + 1` を j 個使ったとすると、C の合計は `i × q + j` と決まります。だから、

```
dp[i][j] = min( dp[i−1][j], dp[i−1][j−1] ) + | A の最初の i 個の合計 − (i q + j) |
```

`N²` = 2500万回で、numpy で1行ずつ計算します。

## 小さい例で確認

入力
```text
3
2 7 6
```

出力
```text
4
```

(5, 5, 5) にします。差は 3 と 1 です。

## コード

```python
import numpy as np

N = int(input())
A = list(map(int, input().split()))
q, r = divmod(sum(A), N)
INF = 10**17
dp = np.full(r + 1, INF, dtype=np.int64)
dp[0] = 0
used = np.arange(r + 1)
total = 0
for i, a in enumerate(A, 1):
    total += a
    dp[1:] = np.minimum(dp[1:], dp[:-1])
    dp += abs(total - i * q - used)
print(dp[r])
```

計算量：O(N²)

## 間違えやすいところ

- 合計がマイナスでも、Python の `divmod` なら余りは 0 以上になります。

## 覚えておきたいこと

隣へ1ずつ動かす回数は、**最初の i 個の合計の差**を足したもの。
