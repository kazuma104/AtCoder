# ABC032 D - ナップサック問題

[問題ページ](https://atcoder.jp/contests/abc032/tasks/abc032_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ナップサック（3通りの解き方）**

## 問題の要約

N 個の荷物（価値 v、重さ w）から、重さの合計が W 以下になるように選び、価値の合計を最大にしてください。次のどれかが成り立ちます。

- N ≤ 30
- すべての重さが 1000 以下
- すべての価値が 1000 以下

## 考え方

条件によって、使える方法が違います。

### ① N ≤ 30：半分全列挙

2^30 通りは多すぎますが、**15個ずつの2つに分ける**と、それぞれ 2^15 = 32768 通りです。

片方の「重さ、価値」を重さの順に並べ、「重さがこれ以下のときの最大の価値」を作っておきます。もう片方の選び方ごとに、残りの重さで取れる最大の価値を二分探索で探します。

### ② 重さが小さい：重さで DP

重さの合計は最大 200×1000 = 20万です。`dp[重さ] = 最大の価値` とします。

### ③ 価値が小さい：価値で DP

価値の合計も最大 20万です。今度は `dp[価値] = 必要な最小の重さ` とします。最後に、重さが W 以下で一番大きい価値を探します。

DP は NumPy でまとめて計算します。

## 小さい例で確認

入力
```text
3 10
15 9
10 6
6 4
```

出力
```text
16
```

1個目だけなら価値15。2個目と3個目なら重さ 6+4 = 10 で、価値 10+6 = 16 になります。

## コード

```python
import numpy as np
from bisect import bisect_right

N, W = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(N)]
values = [v for v, w in items]
weights = [w for v, w in items]


def enumerate_all(part):
    # 選び方を全部作る。(重さ, 価値) のリスト
    result = [(0, 0)]
    for v, w in part:
        result += [(a + w, b + v) for a, b in result]
    return result


if N <= 30:
    first = sorted(enumerate_all(items[:N // 2]))
    second = enumerate_all(items[N // 2:])
    keys = [w for w, v in first]
    best = []  # best[i] = first の i 番目までの最大の価値
    top = 0
    for w, v in first:
        top = max(top, v)
        best.append(top)
    ans = 0
    for w, v in second:
        if w <= W:
            ans = max(ans, v + best[bisect_right(keys, W - w) - 1])
elif max(weights) <= 1000:
    limit = min(W, sum(weights))
    dp = np.zeros(limit + 1, dtype=np.int64)  # dp[重さ] = 最大の価値
    for v, w in items:
        if w <= limit:
            dp[w:] = np.maximum(dp[w:], dp[:limit + 1 - w] + v)
    ans = int(dp.max())
else:
    total = sum(values)
    dp = np.full(total + 1, 10**15, dtype=np.int64)  # dp[価値] = 最小の重さ
    dp[0] = 0
    for v, w in items:
        dp[v:] = np.minimum(dp[v:], dp[:total + 1 - v] + w)
    ans = int(np.nonzero(dp <= W)[0].max())
print(ans)
```

計算量：① O(2^(N/2) × N) ／ ②③ O(N × 20万)

## 間違えやすいところ

- 1つの方法だけでは、どれかの条件で間に合いません。W が 10^9 なので、重さの DP がいつも使えるわけではありません。
- 重さが W より大きい荷物があることに注意します。

## 覚えておきたいこと

制約が何種類もあるときは、**小さいものを DP の添字**にする。N だけが小さいなら半分全列挙。
