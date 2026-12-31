# ABC332 D - Swapping Puzzle

[問題ページ](https://atcoder.jp/contests/abc332/tasks/abc332_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列の並べ方を全部試す**

## 問題の要約

H×W の表 A の、隣り合う行の入れかえと、隣り合う列の入れかえを繰り返して、B と同じにします。最小の回数を求めてください（無理なら −1）。

- H, W ≤ 5

## 考え方

行の並べ方は `5!` = 120 通り、列の並べ方も 120 通りなので、全部の組（14400通り）を試せます。行の入れかえと列の入れかえは、おたがいに影響しません。

並べ方を決めたら、A をその順に並べて、B と同じか調べます。

隣同士の入れかえで、ある並べ方にするための最小の回数は、その並べ方の**転倒数**（前にある方が大きい組の数）です。

## 小さい例で確認

入力
```text
2 2
1 2
3 4
4 3
2 1
```

出力
```text
2
```

行を1回、列を1回入れかえます。

## コード

```python
from itertools import combinations, permutations

H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
B = [list(map(int, input().split())) for _ in range(H)]


def inversions(p):
    return sum(x > y for x, y in combinations(p, 2))


best = 10**9
for p in permutations(range(H)):
    for q in permutations(range(W)):
        if all(A[p[i]][q[j]] == B[i][j] for i in range(H) for j in range(W)):
            best = min(best, inversions(p) + inversions(q))
print(best if best < 10**9 else -1)
```

計算量：O(H! W! H W)

## 間違えやすいところ

- 同じ数があると、いくつもの並べ方で一致します。回数の最小を選びます。

## 覚えておきたいこと

隣同士の入れかえの最小回数は、**転倒数**。
