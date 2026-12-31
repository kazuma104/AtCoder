# ABC208 D - Shortest Path Queries 2

[問題ページ](https://atcoder.jp/contests/abc208/tasks/abc208_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ワーシャルフロイドの途中経過**

## 問題の要約

N 個の町と一方通行の道があります。f(s, t, k) を「途中で番号 k 以下の町だけを通ってよいときの、s から t への最短時間（行けなければ 0）」とします。全部の s, t, k についての合計を求めてください。

- N ≤ 400

## 考え方

これは、**ワーシャルフロイド法**の途中経過そのものです。

ワーシャルフロイド法は、「途中で使える町」を 1, 2, 3, ... と1つずつ増やします。町 k を使えるようにすると、

```
d[s][t] = min(d[s][t], d[s][k] + d[k][t])
```

と更新され、この時点の d[s][t] が f(s, t, k) です。k ごとに、行ける所の合計を足していけば終わりです。

`400³` = 6400万回なので、numpy で表全体をまとめて計算します。

## 小さい例で確認

入力
```text
3 2
1 2 3
2 3 2
```

出力
```text
25
```

k=1 で 3+2 = 5、k=2 と k=3 では 1→3 の 5 も増えて 10 ずつ。合計 25 です。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

N, M = map(int, input().split())
INF = 10**12
d = np.full((N, N), INF, dtype=np.int64)
for i in range(N):
    d[i, i] = 0
for _ in range(M):
    a, b, c = map(int, input().split())
    d[a - 1, b - 1] = c

ans = 0
for k in range(N):
    d = np.minimum(d, d[:, k:k + 1] + d[k:k + 1, :])
    ans += int(d[d < INF].sum())
print(ans)
```

計算量：O(N³)

## 間違えやすいところ

- 行けない所の INF を足してしまわないようにします。

## 覚えておきたいこと

ワーシャルフロイド法の外側のループは、**「途中で使える町」を増やす**こと。
