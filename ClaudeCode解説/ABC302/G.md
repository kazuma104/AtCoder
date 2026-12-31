# ABC302 G - Sort from 1 to 4

[問題ページ](https://atcoder.jp/contests/abc302/tasks/abc302_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：短い輪から先に直す**

## 問題の要約

1〜4 の数の列を、2つの場所の入れかえで、小さい順に並べます。最小の回数を求めてください。

- N ≤ 2×10^5

## 考え方

並べ終わった後の列とくらべると、「今 a があるが、本当は b があるべき場所」が分かります。その個数を `count[a][b]` とします。これを a から b への矢印と考えます。

矢印の輪を作ると、長さ k の輪は `k − 1` 回の入れかえで直せます。短い輪にたくさん分けるほど、回数が少なくて済みます。だから、**短い輪から順に**使います。

1. 長さ2の輪（a→b と b→a）：1回で2か所が直る
2. 長さ3の輪：2回で3か所が直る
3. 残りは長さ4の輪：3回で4か所が直る

数が4種類しかないので、輪の種類も少なく、個数を数えるだけで済みます。長さ2の輪を全部使った後の、長さ3の輪の使い方も、どの順番でも合計は同じになります。

## 小さい例で確認

入力
```text
6
3 4 1 1 2 4
```

出力
```text
3
```

並べると 1 1 2 3 4 4 です。

## コード

```python
from itertools import permutations

N = int(input())
A = list(map(int, input().split()))
count = [[0] * 5 for _ in range(5)]
for a, b in zip(A, sorted(A)):
    count[a][b] += 1
ans = 0
for length in (2, 3, 4):
    for p in permutations(range(1, 5), length):
        arrows = [(p[i], p[(i + 1) % length]) for i in range(length)]
        k = min(count[a][b] for a, b in arrows)
        for a, b in arrows:
            count[a][b] -= k
        ans += k * (length - 1)
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- a から a への矢印（もう合っている場所）は、使いません。

## 覚えておきたいこと

入れかえの最小回数は、**輪をできるだけ多く（短く）作る**。
