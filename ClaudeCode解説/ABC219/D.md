# ABC219 D - Strange Lunchbox

[問題ページ](https://atcoder.jp/contests/abc219/tasks/abc219_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：必要な分より多くてもよいDP**

## 問題の要約

N 種類の弁当があり、たこ焼き A_i 個とたい焼き B_i 個が入っています。たこ焼き X 個以上、たい焼き Y 個以上にするために必要な、最小の弁当の数を求めてください（無理なら −1）。

- N, X, Y, A_i, B_i ≤ 300

## 考え方

`dp[i][j]` = 「たこ焼き i 個以上、たい焼き j 個以上」にするための最小の数、とします。`dp[0][0] = 0` です。

弁当 (a, b) を買うと、その前に必要だったのは `i − a` 個以上と `j − b` 個以上です。マイナスになったら、0 と同じです。

```
dp[i][j] = min(dp[i][j], dp[max(0, i−a)][max(0, j−b)] + 1)
```

表は 301×301 で、弁当は300種類なので、約2700万回の計算です。numpy で表全体をまとめて計算します。

## 小さい例で確認

入力
```text
3
5 6
2 1
3 4
2 3
```

出力
```text
2
```

2番目と3番目で 5 個と 7 個になります。

## コード

```python
import numpy as np

N = int(input())
X, Y = map(int, input().split())
INF = 10**9
dp = np.full((X + 1, Y + 1), INF)
dp[0, 0] = 0
rows = np.arange(X + 1)
cols = np.arange(Y + 1)
for _ in range(N):
    a, b = map(int, input().split())
    before = dp[np.maximum(rows - a, 0)][:, np.maximum(cols - b, 0)]
    dp = np.minimum(dp, before + 1)
print(dp[X, Y] if dp[X, Y] < INF else -1)
```

計算量：O(NXY)

## 間違えやすいところ

- 個数の合計をそのまま状態にすると、9万×9万の表になってしまいます。

## 覚えておきたいこと

「○個以上」が条件なら、**足りている分は 0 にまとめる**。
