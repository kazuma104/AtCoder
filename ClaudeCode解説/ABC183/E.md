# ABC183 E - Queen on Grid

[問題ページ](https://atcoder.jp/contests/abc183/tasks/abc183_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3方向の累積和**

## 問題の要約

壁のあるマス目を、左上から右下へ進みます。クイーンは1手で、右・下・右下に好きなだけ（壁を越えずに）進めます。行き方は何通りですか。

- H, W ≤ 2000

## 考え方

`dp[i][j]` = マス (i, j) に着く方法の数、とします。

(i, j) に来る直前の場所は、左・上・左上の直線上の、壁に当たるまでの全部のマスです。毎回全部を足すと遅いので、**方向ごとの合計**を持っておきます。

```
横の合計[i][j] = 横の合計[i][j−1] + dp[i][j−1]
```

縦と斜めも同じです。壁のマスでは、合計を全部 0 に戻します。

マスは最大400万個なので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
2 2
..
..
```

出力
```text
3
```

右→下、下→右、右下の3通りです。

## コード

```python
H, W = map(int, input().split())
MOD = 10**9 + 7
# 1つ上の行の「縦の合計」と「斜めの合計」（自分のマスの分も含む）
up = [0] * (W + 1)
diagonal = [0] * (W + 1)
ways = 0
for i in range(H):
    row = input()
    left = 0
    before = 0  # 書き換える前の、左上の値
    for j in range(W):
        saved = diagonal[j]
        if row[j] == "#":
            ways = left = 0
            up[j] = diagonal[j] = 0
        else:
            ways = (left + up[j] + before) % MOD
            if i == 0 and j == 0:
                ways = 1
            left = (left + ways) % MOD
            up[j] = (up[j] + ways) % MOD
            diagonal[j] = (before + ways) % MOD
        before = saved
print(ways)
```

計算量：O(HW)

## 間違えやすいところ

- 斜めの値は、書き換える前の左上の値を使います。

## 覚えておきたいこと

直線上の全部から来る DP は、**方向ごとの累積和**で速くする。
