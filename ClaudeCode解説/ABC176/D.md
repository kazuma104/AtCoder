# ABC176 D - Wizard in Maze

[問題ページ](https://atcoder.jp/contests/abc176/tasks/abc176_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0-1 BFS**

## 問題の要約

迷路で、上下左右の道へは歩いて移動でき、自分を中心とした 5×5 の範囲の道へはワープできます。ゴールまでに使う**ワープの最小回数**を求めてください。着けないなら −1 です。

- H, W ≤ 1000

## 考え方

### 普通の BFS では困る理由

数えたいのは移動回数ではなくワープ回数です。

- 歩く → コスト **0**
- ワープ → コスト **1**

普通の BFS は、1手のコストが全部同じときの方法なので、そのままでは使えません。

### 0-1 BFS

両端から出し入れできるキュー `deque` を使い、入れる場所を分けます。

- 歩いて行けるマス → **先頭**に入れる（コストが増えないので、すぐ調べる）
- ワープで行けるマス → **末尾**に入れる（コストが1増えるので、後回し）

こうするとキューの中は常にコストの小さい順に並び、先頭から取るだけで、コストの小さいマスから順に確定できます。

### 高速化の工夫

マスは最大 100万個、1マスにつき24方向を調べます。そこで迷路の外側を**厚さ2の壁**で囲みました。ワープは最大2マスしか進まないので、迷路の外かどうかの判定が不要になります。

## 小さい例で確認

入力
```text
1 5
1 1
1 5
.#.#.
```

出力
```text
2
```

歩ける隣のマスはありません。1列目 → 3列目 → 5列目と、2回ワープして到着します。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline


def main():
    H, W = map(int, input().split())
    ch, cw = map(int, input().split())
    dh, dw = map(int, input().split())

    # 周囲を2マスの壁で囲み、1次元配列にする(範囲外チェックが不要になる)
    width = W + 4
    grid = "#" * (width * 2)
    for _ in range(H):
        grid += "##" + input().strip() + "##"
    grid += "#" * (width * 2)

    start = (ch + 1) * width + (cw + 1)
    goal = (dh + 1) * width + (dw + 1)

    walk = (1, -1, width, -width)
    warp = [dy * width + dx for dy in range(-2, 3) for dx in range(-2, 3)
            if abs(dy) + abs(dx) >= 2]

    INF = 10**9
    dist = [INF] * len(grid)
    dist[start] = 0
    done = [False] * len(grid)
    queue = deque([start])

    while queue:
        v = queue.popleft()
        if done[v]:
            continue
        done[v] = True
        d = dist[v]
        for move in walk:  # コスト0 → 先頭に入れる
            u = v + move
            if grid[u] == "." and d < dist[u]:
                dist[u] = d
                queue.appendleft(u)
        for move in warp:  # コスト1 → 末尾に入れる
            u = v + move
            if grid[u] == "." and d + 1 < dist[u]:
                dist[u] = d + 1
                queue.append(u)

    print(dist[goal] if dist[goal] < INF else -1)


if __name__ == "__main__":
    main()
```

計算量：O(HW × 24)

## 間違えやすいところ

- 同じマスがキューに複数回入ることがあります。確定済みの印 `done` で、2回目以降を飛ばします。
- 入力の座標は1から始まります。
- 処理が多いので、提出は **PyPy** がおすすめです。

## 覚えておきたいこと

コストが **0 と 1 だけ**の最短経路は 0-1 BFS。0 は先頭、1 は末尾。
