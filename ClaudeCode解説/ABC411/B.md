# ABC411 B - Distance Table

[問題ページ](https://atcoder.jp/contests/abc411/tasks/abc411_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つずつ足していく**

## 問題の要約

N 個の駅が並び、となりとの距離が D_i です。i < j の全部の組の距離を、i ごとに 1 行ずつ出力してください。

- N ≤ 50

## 考え方

駅 i から始めて、D を順に足していけば、次の駅、その次の駅、… への距離が求まります。

## 小さい例で確認

入力
```text
5
5 10 2 3
```

出力
```text
5 15 17 20
10 12 15
2 5
3
```

1 行目は駅 1 からの距離です。

## コード

```python
from itertools import accumulate

N = int(input())
D = list(map(int, input().split()))
for i in range(N - 1):
    print(*accumulate(D[i:]))
```

計算量：O(N²)

## 間違えやすいところ

- 行ごとに、合計を 0 から始め直します。

## 覚えておきたいこと

順に足した合計の列は `accumulate`（累積和）。
