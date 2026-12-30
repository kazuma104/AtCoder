# ABC184 E - Third Avenue

[問題ページ](https://atcoder.jp/contests/abc184/tasks/abc184_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：テレポートは1回だけ**

## 問題の要約

マス目を、上下左右に1秒で動くか、同じ文字のマスへ1秒でテレポートします。S から G までの最短の時間を求めてください。

- H, W ≤ 2000

## 考え方

1回の移動がどれも1秒なので、**幅優先探索（BFS）**を使います。

問題はテレポートです。同じ文字のマスが100万個あると、それぞれから100万個へ行けるので、全部調べると大変な回数になります。

でも、ある文字のテレポートを**最初に使えるとき**に、その文字のマスは全部訪れます。2回目以降に使っても、新しいマスは増えません。だから、テレポートは**文字ごとに1回だけ**調べれば十分です。

マスが400万個あるので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
1 7
Sa.#.aG
```

出力
```text
3
```

S → a、テレポートで a、G で3秒です。

## コード

```python
import sys


def main():
    H, W = map(int, sys.stdin.readline().split())
    WIDTH = W + 1
    # 周りに壁を付けて1列にする
    grid = "#" * WIDTH + "".join(sys.stdin.readline().strip() + "#" for _ in range(H)) + "#" * WIDTH
    places = {}
    for i, c in enumerate(grid):
        if "a" <= c <= "z":
            places.setdefault(c, []).append(i)

    start, goal = grid.index("S"), grid.index("G")
    dist = [-1] * len(grid)
    dist[start] = 0
    queue = [start]
    for v in queue:
        d = dist[v] + 1
        for to in (v - 1, v + 1, v - WIDTH, v + WIDTH):
            if dist[to] < 0 and grid[to] != "#":
                dist[to] = d
                queue.append(to)
        if grid[v] in places:
            for to in places.pop(grid[v]):  # 1回使ったら消す
                if dist[to] < 0:
                    dist[to] = d
                    queue.append(to)
    print(dist[goal])


main()
```

計算量：O(HW)

## 間違えやすいところ

- 文字のマスにいても、テレポートを使わずに歩くこともできます。

## 覚えておきたいこと

グループ全体への移動は、**グループごとに1回だけ**調べる。
