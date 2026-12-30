# ABC303 G - Bags Game

[問題ページ](https://atcoder.jp/contests/abc303/tasks/abc303_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りの長さをそろえて、最小値をまとめて求める**

## 問題の要約

1列に並んだ袋を、高橋さんと青木さんが交互に端から取ります。「1個取る」「A 円払って B 個取る」「C 円払って D 個取る」のどれかを選びます（足りなければ全部取る）。最善を尽くしたときの「高橋さんの利得 − 青木さんの利得」を求めてください。

- N ≤ 3000

## 考え方

`dp[l][n]` = 左端が l、長さ n の列が残っているとき、これから取る人の「自分の利得 − 相手の利得」の最大、とします。

- 左端を取る：`x[l] − dp[l+1][n−1]`
- 右端を取る：`x[l+n−1] − dp[l][n−1]`
- A 円払って B 個取る：残りは長さ `m = n − B` の列で、左端は `l, l+1, …, l+B` のどれか

3つ目は、取った数の合計が `S(l, n) − S(残り)` なので、`S(残り) + dp[残り]` を e とすると、

```
S(l, n) − A − （e[l], …, e[l+B] の最小値）
```

です。

### 最小値をまとめて求める

長さ m の列について、「幅 B+1 の区間の最小値」を全部の l で求めます。「幅 1, 2, 4, 8, … の最小値」を順に作っていけば、numpy で log 回の計算で済みます。

長さ n の短い順に計算すれば、全体で `N² log N` です。

## 小さい例で確認

入力
```text
5 10 2 1000000000 1
1 100 1 1 1
```

出力
```text
90
```

10円払って、左の2個を取ります（101 − 10 = 91）。残りは 1 が3個で、相手から順に1個ずつ取ると、相手が1得をします。

## コード

```python
import numpy as np

N, A, B, C, D = map(int, input().split())
X = np.array(input().split(), dtype=np.int64)
S = np.concatenate([[0], np.cumsum(X)])


def window_min(e, width):  # e[i], ..., e[i + width - 1] の最小値
    size = 1
    while size * 2 <= width:
        e = np.minimum(e[:-size], e[size:])
        size *= 2
    if size < width:
        k = width - size
        e = np.minimum(e[:-k], e[k:])
    return e


small = {}  # (払う金額の種類, 残りの長さ) → 最小値の列
dp = np.zeros(N + 1, dtype=np.int64)  # 長さ 0
for n in range(N + 1):
    if n > 0:
        total = S[n:] - S[:-n]
        new = np.maximum(X[:N - n + 1] - dp[1:], X[n - 1:] - dp[:-1])
        for kind, cost, take in ((0, A, B), (1, C, D)):
            if n <= take:
                new = np.maximum(new, total - cost)
            else:
                new = np.maximum(new, total - cost - small.pop((kind, n - take)))
        dp = new
    e = dp + (S[n:] - S[:N - n + 1])
    for kind, take in ((0, B), (1, D)):
        if n > 0 and n + take <= N:
            small[kind, n] = window_min(e, take + 1)
print(int(dp[0]))
```

計算量：O(N² log N)

## 間違えやすいところ

- 「残りが B 個以下」なら、全部取って終わりです。

## 覚えておきたいこと

区間 DP で「少し短い区間の最小値」が必要なら、**同じ長さの行ごとに、幅の決まった最小値**をまとめて求める。
