# ABC358 C - Popcorn

[問題ページ](https://atcoder.jp/contests/abc358/tasks/abc358_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：売り場の選び方を全部試す**

## 問題の要約

N 個の売り場があり、それぞれ売っている味が分かっています。M 種類の味を全部買うために行く売り場の数の最小を求めてください。

- N, M ≤ 10

## 考え方

売り場の選び方は `2^10` = 1024 通りなので、**全部試せます**。

売り場ごとの味を**ビット**で表すと、選んだ売り場の OR が全部 1 なら、全部の味がそろいます。

少ない個数から順に、組み合わせ（`combinations`）を試して、最初に見つかった個数が答えです。

## 小さい例で確認

入力
```text
3 5
oooxx
xooox
xxooo
```

出力
```text
2
```

1番目と3番目で全部そろいます。

## コード

```python
from itertools import combinations

N, M = map(int, input().split())
shops = [int(input().replace("o", "1").replace("x", "0"), 2) for _ in range(N)]


def solve():
    for k in range(1, N + 1):
        for c in combinations(shops, k):
            taste = 0
            for s in c:
                taste |= s
            if taste == (1 << M) - 1:
                return k


print(solve())
```

計算量：O(2^N × N)

## 間違えやすいところ

- 味の多い売り場から順に選ぶ方法では、最小にならないことがあります。

## 覚えておきたいこと

N が 10 くらいなら、**選び方を全部試す**。集合は OR で合わせる。
