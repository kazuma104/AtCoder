# ABC295 C - Socks

[問題ページ](https://atcoder.jp/contests/abc295/tasks/abc295_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：色ごとに2で割る**

## 問題の要約

色の付いた靴下が N 枚あります。同じ色の2枚でペアを作るとき、最大で何ペアできますか。

- N ≤ 5×10^5

## 考え方

色ごとに別々に考えます。ある色の靴下が c 枚あれば、`c ÷ 2`（切り捨て）ペアできます。

色ごとの枚数は `Counter` で数え、全部の色について足せばよいです。

## 小さい例で確認

入力
```text
5
4 1 7 4 4
```

出力
```text
1
```

色4が3枚あるので、1ペアです。

## コード

```python
from collections import Counter

N = int(input())
print(sum(c // 2 for c in Counter(input().split()).values()))
```

計算量：O(N)

## 間違えやすいところ

- `N ÷ 2` ではありません。色が違うとペアになりません。

## 覚えておきたいこと

グループごとに分けて、**個数を割る**。
