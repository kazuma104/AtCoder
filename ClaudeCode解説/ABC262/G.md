# ABC262 G - LIS with Stack

[問題ページ](https://atcoder.jp/contests/abc262/tasks/abc262_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値の範囲も持つ区間DP**

## 問題の要約

数列 A を順に見て、スタックに積むか捨てるかを選びます。スタックの一番上は、いつでも X の最後に移せます。X が小さい順（同じでもよい）になるように、X の長さを最大にしてください。

- N ≤ 50、a_i ≤ 50

## 考え方

`dp[l][r][lo][hi]` = 「l〜r−1 番目だけを使い、スタックが空から始まって空で終わり、出てくる値が全部 lo〜hi のとき」の最大の長さ、とします。

l 番目の数 a について、

- **捨てる** → `dp[l+1][r][lo][hi]`
- **積む** → いつか出てきます。a より前に出るのは l+1〜m−1 番目の中のもの、後に出るのは m〜r−1 番目の中のもの、と分かれます

```
dp[l+1][m][lo][a] + 1 + dp[m][r][a][hi]
```

X は小さい順なので、a より前は lo〜a、a より後は a〜hi の値だけを使えます。m を全部試して最大をとります。

lo と hi の全部の組を、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
4
3 1 2 3
```

出力
```text
4
```

3 を積み、1 と 2 を積んではすぐに移し、最後に 3 を2つ移します。

## コード

```python
import numpy as np

N = int(input())
A = list(map(int, input().split()))
V = 51
dp = np.zeros((N + 1, N + 1, V, V), dtype=np.int64)
for l in range(N - 1, -1, -1):
    a = A[l]
    for r in range(l + 1, N + 1):
        now = dp[l + 1, r].copy()  # 捨てる
        before = dp[l + 1, l + 1:r + 1, :a + 1, a]  # m ごと、lo ごと
        after = dp[np.arange(l + 1, r + 1), r, a, a:]  # m ごと、hi ごと
        both = (before[:, :, None] + after[:, None, :]).max(axis=0) + 1
        now[:a + 1, a:] = np.maximum(now[:a + 1, a:], both)
        dp[l, r] = now
print(int(dp[0, N, 0, V - 1]))
```

計算量：O(N³ × V²)（numpy でまとめて計算）

## 間違えやすいところ

- 同じ値が並んでもよい（広義の単調増加）です。

## 覚えておきたいこと

スタックの出し入れは、**「積んでから出るまで」が区間**になるので区間 DP。
