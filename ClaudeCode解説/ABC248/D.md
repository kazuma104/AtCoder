# ABC248 D - Range Count Query

[問題ページ](https://atcoder.jp/contests/abc248/tasks/abc248_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値ごとの場所のリストで二分探索**

## 問題の要約

数列 A の L〜R 番目の中に、値 X がいくつあるか答えてください（質問は Q 個）。

- N, Q ≤ 2×10^5

## 考え方

値ごとに、「出てくる場所」を小さい順に並べたリストを作っておきます。

X のリストの中で、L 以上 R 以下の場所の個数は、二分探索2回で求まります。

```
bisect_right(リスト, R) − bisect_left(リスト, L)
```

## 小さい例で確認

入力
```text
5
1 2 1 1 3
2
1 3 1
4 5 2
```

出力
```text
2
0
```

1 の場所は 1, 3, 4 で、1〜3 には2個あります。

## コード

```python
import sys
from bisect import bisect_left, bisect_right
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
places = [[] for _ in range(N + 1)]
for i, a in enumerate(A, 1):
    places[a].append(i)
for _ in range(int(input())):
    l, r, x = map(int, input().split())
    print(bisect_right(places[x], r) - bisect_left(places[x], l))
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 質問のたびに数えると、最大で400億回になります。

## 覚えておきたいこと

「区間の中の X の個数」は、**X の場所のリストで二分探索**。
