# ABC288 E - Wish List

[問題ページ](https://atcoder.jp/contests/abc288/tasks/abc288_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：何個買ったかで、選べる値段が決まる**

## 問題の要約

N 個の商品があり、欲しいものが M 個あります。残っている商品の中で番号が j 番目に小さいものを買うと、定価 A に C_j 円が加わります。欲しいものを全部買う最小の費用を求めてください（ほかの商品を買ってもよい）。

- N ≤ 5000

## 考え方

買う商品の集合を決めたとします。商品 i より前の番号で買うものが j 個あるとき、商品 i を買うタイミングを、「前の j 個のうち何個を買った後にするか」で自由に選べます。

すると、商品 i は、残りの中で `i − j` 番目から `i` 番目までの**どれにでも**できるので、追加の費用は

```
min(C_{i−j}, …, C_i)
```

です。しかも、商品ごとに別々に、一番良いタイミングを選べます（小さい番号の順に、入れる位置を決めていけばよい）。

### DP

`dp[j]` = 商品 i までを見て、j 個買うときの最小の費用

- 買う：`dp[j + 1] ← dp[j] + A_i + min(C_{i−j}〜C_i)`
- 買わない（欲しいものでないときだけ）：`dp[j] ← dp[j]`

`min(C_{i−j}〜C_i)` は、C_i から前へ順に最小値をとっていけば、全部の j について一度に求まります。

## 小さい例で確認

入力
```text
3 1
5 1 9
4 2 6
2
```

出力
```text
3
```

商品2を最初に買うと、1 + 2 = 3 です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
A = list(map(int, input().split()))
C = np.array(input().split(), dtype=np.int64)
want = set(map(int, input().split()))
INF = 10**17
dp = np.full(N + 1, INF, dtype=np.int64)
dp[0] = 0
for i in range(1, N + 1):
    # low[j] = min(C_{i-j}, …, C_i)
    low = np.minimum.accumulate(C[:i][::-1])
    buy = dp[:i] + A[i - 1] + low
    if i in want:
        dp[0] = INF
        dp[1:i + 1] = buy
    else:
        dp[1:i + 1] = np.minimum(dp[1:i + 1], buy)
print(dp.min())
```

計算量：O(N²)

## 間違えやすいところ

- 欲しくない商品を買うと、番号がずれて安くなることがあります。

## 覚えておきたいこと

買う順番は、**「自分より前を何個買うか」だけ**が大事。その範囲の最小を選べる。
