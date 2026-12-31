# ABC273 D - LRUD Instructions

[問題ページ](https://atcoder.jp/contests/abc273/tasks/abc273_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ごと・列ごとの壁を二分探索**

## 問題の要約

とても大きな盤に N 個の壁があります。「上下左右のどれかの向きに l マス進む（壁か盤の端で止まる）」指示を Q 回行い、毎回の後の場所を答えてください。

- 盤の大きさ ≤ 10^9、N, Q ≤ 2×10^5

## 考え方

1マスずつ動かすと遅いです。右に進むなら、「同じ行で、自分より右にある一番近い壁」が分かれば、一度に進めます。

- `rows[r]` = r 行目の壁の列番号を、小さい順に並べたリスト
- `cols[c]` = c 列目の壁の行番号を、小さい順に並べたリスト

を作っておき、**二分探索**で一番近い壁を見つけます。壁の1つ手前と、l マス先の、近い方まで進みます。

盤の端の外側（0 と H+1、W+1）にも壁があると考えると、場合分けが減ります。

行の数は多いので、壁のある行だけを辞書で持ちます。

## 小さい例で確認

入力
```text
4 4 3 2
1
1 2
3
U 3
R 9
D 1
```

出力
```text
2 2
2 4
3 4
```

(1,2) の壁で、2行目で止まります。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

H, W, r, c = map(int, input().split())
rows, cols = {}, {}
for _ in range(int(input())):
    a, b = map(int, input().split())
    rows.setdefault(a, [0, W + 1]).append(b)
    cols.setdefault(b, [0, H + 1]).append(a)
for walls in rows.values():
    walls.sort()
for walls in cols.values():
    walls.sort()

for _ in range(int(input())):
    d, l = input().split()
    l = int(l)
    if d in "LR":
        walls = rows.get(r, (0, W + 1))
        i = bisect_left(walls, c)
        c = max(c - l, walls[i - 1] + 1) if d == "L" else min(c + l, walls[i] - 1)
    else:
        walls = cols.get(c, (0, H + 1))
        i = bisect_left(walls, r)
        r = max(r - l, walls[i - 1] + 1) if d == "U" else min(r + l, walls[i] - 1)
    print(r, c)
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 壁のない行や列でも、盤の端で止まります。

## 覚えておきたいこと

「進んだ先で一番近い壁」は、**行ごと・列ごとに並べて二分探索**。
