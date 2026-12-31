# ABC478 B - Topping

[問題ページ](https://atcoder.jp/contests/abc478/tasks/abc478_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの選び方を全部試す**

## 問題の要約

N 種類のトッピングがあり、i 番目は価格 i、嬉しさ W_i です。違う 3 種類を、価格の合計が V 以下になるように選びます。嬉しさの合計の最大を求めてください。

- N ≤ 100

## 考え方

3 つの選び方は約 16 万通りなので、全部試します。

## 小さい例で確認

入力
```text
4 7
5 1 2 9
```

出力
```text
15
```

1, 2, 4 番目で価格 7、嬉しさは 5 + 1 + 9 です。

## コード

```python
from itertools import combinations

N, V = map(int, input().split())
W = list(map(int, input().split()))
print(max(W[a - 1] + W[b - 1] + W[c - 1]
          for a, b, c in combinations(range(1, N + 1), 3) if a + b + c <= V))
```

計算量：O(N³)

## 間違えやすいところ

- 価格は W ではなく、番号そのものです。

## 覚えておきたいこと

3 つを選ぶのは `combinations(…, 3)`。
