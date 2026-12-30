# ABC241 F - Skate

[問題ページ](https://atcoder.jp/contests/abc241/tasks/abc241_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：止まれる場所だけをたどる**

## 問題の要約

H×W のスケート場に N 個の障害物があります。上下左右のどれかを選ぶと、障害物に当たるまで進み、1つ手前で止まります（障害物がない方向には進めません）。スタートからゴールに止まる最小の回数を求めてください。

- H, W ≤ 10^9、N ≤ 10^5

## 考え方

マスは多すぎますが、**止まる場所は障害物の隣だけ**なので、最大でも 4N 個くらいです。だから、普通の**幅優先探索（BFS）**ができます。

次に止まる場所は、同じ行（列）の障害物の中から、二分探索ですぐに見つかります。

- `row[x]` = x 行目の障害物の列番号を、小さい順に並べたもの
- `col[y]` = y 列目の障害物の行番号を、小さい順に並べたもの

左右は row[x]、上下は col[y] で、自分のすぐ前と後ろの障害物を探します。

## 小さい例で確認

入力
```text
5 5 2
1 1
4 3
1 4
5 3
```

出力
```text
2
```

右に進んで (1,3) で止まり、下に進んで (4,3) で止まります。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

H, W, N = map(int, input().split())
sx, sy = map(int, input().split())
gx, gy = map(int, input().split())
row = {}  # 行ごとの障害物の列番号
col = {}  # 列ごとの障害物の行番号
for _ in range(N):
    x, y = map(int, input().split())
    row.setdefault(x, []).append(y)
    col.setdefault(y, []).append(x)
for blocks in list(row.values()) + list(col.values()):
    blocks.sort()

dist = {(sx, sy): 0}
queue = [(sx, sy)]
for x, y in queue:
    nexts = []
    blocks = row.get(x, [])
    i = bisect_left(blocks, y)
    if i > 0:  # 左に障害物がある
        nexts.append((x, blocks[i - 1] + 1))
    if i < len(blocks):
        nexts.append((x, blocks[i] - 1))
    blocks = col.get(y, [])
    i = bisect_left(blocks, x)
    if i > 0:
        nexts.append((blocks[i - 1] + 1, y))
    if i < len(blocks):
        nexts.append((blocks[i] - 1, y))
    for p in nexts:
        if p not in dist:
            dist[p] = dist[x, y] + 1
            queue.append(p)
print(dist.get((gx, gy), -1))
```

計算量：O(N log N)

## 間違えやすいところ

- ゴールは「通り過ぎる」のではなく、「止まる」必要があります。

## 覚えておきたいこと

盤面が大きくても、**実際に行く場所が少なければ** BFS ができる。
