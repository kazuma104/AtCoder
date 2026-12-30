# ABC190 C - Bowls and Dishes

[問題ページ](https://atcoder.jp/contests/abc190/tasks/abc190_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：選び方を全部試す**

## 問題の要約

K 人がそれぞれ、2枚の皿のどちらかにボールを置きます。「皿 A_i と B_i の両方にボールがある」という条件が、最大で何個満たされるか求めてください。

- K ≤ 16、M ≤ 100

## 考え方

K 人の選び方は `2^16` = 65536 通りなので、全部試します。それぞれについて、M 個の条件を調べても、全部で約650万回です。

`itertools.product` を使うと、「それぞれが2つから1つ選ぶ」組み合わせを全部作れます。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
2
1 3
2 3
```

出力
```text
1
```

1 と 2 に置けば、条件1を満たします。

## コード

```python
from itertools import product

N, M = map(int, input().split())
conditions = [tuple(map(int, input().split())) for _ in range(M)]
K = int(input())
people = [tuple(map(int, input().split())) for _ in range(K)]

best = 0
for choice in product(*people):
    dishes = set(choice)
    count = sum(1 for a, b in conditions if a in dishes and b in dishes)
    best = max(best, count)
print(best)
```

計算量：O(2^K × M)

## 間違えやすいところ

- 同じ皿に2人が置いても問題ありません。

## 覚えておきたいこと

2択が16回くらいなら、**全部試せる**。
