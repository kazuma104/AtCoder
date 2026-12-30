# ABC007 C - 幅優先探索

[問題ページ](https://atcoder.jp/contests/abc007/tasks/abc007_3) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：幅優先探索（BFS）**

## 問題の要約

迷路のスタートからゴールまで、上下左右に進むときの最小の手数を求めてください。

- 盤面は 50×50 以下、まわりは壁

## 考え方

### 近いマスから順に広げる

スタートを 0 として、1手で行けるマス、2手で行けるマス……と順番に距離を決めていきます。水が広がるイメージです。近い順に調べるので、**最初に着いたときの手数が最短**になります。

### キューを使う

「先に見つけたマスを先に調べる」ために、キュー（待ち行列）を使います。Python では `deque` です。

1. 先頭からマスを取り出す
2. 上下左右で、道であり、まだ訪れていないマスの距離を「今の距離 + 1」にする
3. そのマスを末尾に入れる

`dist` を −1 で初期化しておくと、「まだ訪れていない」の印にもなります。

## 小さい例で確認

入力
```text
4 5
2 2
3 4
#####
#...#
#.#.#
#####
```

出力
```text
3
```

右へ2回、下へ1回で、3手です。

## コード

```python
from collections import deque

R, C = map(int, input().split())
sy, sx = map(int, input().split())
gy, gx = map(int, input().split())
grid = [input() for _ in range(R)]

sy, sx, gy, gx = sy - 1, sx - 1, gy - 1, gx - 1  # 0 始まりに直す

dist = [[-1] * C for _ in range(R)]
dist[sy][sx] = 0
queue = deque([(sy, sx)])

while queue:
    y, x = queue.popleft()
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ny, nx = y + dy, x + dx
        if grid[ny][nx] == "." and dist[ny][nx] == -1:
            dist[ny][nx] = dist[y][x] + 1
            queue.append((ny, nx))

print(dist[gy][gx])
```

計算量：O(RC)

## 間違えやすいところ

- 座標は 行(y)、列(x) の順で、1から始まります。
- `popleft()` ではなく `pop()` を使うと深さ優先探索になり、最短になりません。
- この問題はまわりが必ず壁なので、範囲外の確認を省けます。普通の迷路では必要です。

## 覚えておきたいこと

1手のコストが同じ最短経路は **BFS**。
