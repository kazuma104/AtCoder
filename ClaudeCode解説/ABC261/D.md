# ABC261 D - Flipping and Bonus

[問題ページ](https://atcoder.jp/contests/abc261/tasks/abc261_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：カウンタの数を状態にする**

## 問題の要約

N 回コインを投げます。i 回目が表ならカウンタを1増やして X_i 円、裏ならカウンタを 0 にもどします。カウンタが C_j になるたびに Y_j 円のボーナスがあります。最大で何円もらえますか。

- N ≤ 5000

## 考え方

`dp[j]` = 今のカウンタが j のときの、もらえるお金の最大、とします。i 回目を投げると、

- 表：カウンタ j−1 → j。`dp[j−1] + X_i + bonus[j]`
- 裏：どのカウンタからでも 0 へ。`max(dp)`

計算は `N²` = 2500万回なので、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3 1
5 1 9
2 10
```

出力
```text
25
```

表・表・表で 5 + (1+10) + 9 = 25 です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
X = list(map(int, input().split()))
bonus = np.zeros(N + 1, dtype=np.int64)
for _ in range(M):
    c, y = map(int, input().split())
    bonus[c] = y
dp = np.zeros(1, dtype=np.int64)  # i 回投げた後は、カウンタは 0 〜 i
for i in range(1, N + 1):
    new = np.empty(i + 1, dtype=np.int64)
    new[1:] = dp + X[i - 1] + bonus[1:i + 1]  # 表
    new[0] = dp.max()  # 裏
    dp = new
print(int(dp.max()))
```

計算量：O(N²)

## 間違えやすいところ

- ボーナスは、同じ数になるたびに何度でももらえます。

## 覚えておきたいこと

「続けた回数」で変わるなら、**続けた回数を DP の状態**にする。
