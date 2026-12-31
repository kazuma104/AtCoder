# ABC317 E - Avoid Eye Contact

[問題ページ](https://atcoder.jp/contests/abc317/tasks/abc317_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：見られているマスに先に印を付ける**

## 問題の要約

H×W のマスに、壁や、4方向のどれかを向いた人がいます。人の視線はまっすぐのびて、壁や人でさえぎられます。視線に入らずに S から G へ行く最小の移動回数を求めてください（無理なら −1）。

- H, W ≤ 2000

## 考え方

### 1. 視線に印を付ける

人ごとに、向いている方向へ1マスずつ進み、空きマス「.」である間、「見られている」印を付けます。

1つのマスを通る視線は、4方向から1本ずつまで（同じ向きの視線は、途中の人でさえぎられる）なので、全体で `4HW` 回以下です。

### 2. 幅優先探索

壁・人・見られているマスを通らずに、S から G へ進みます。

400万マスあるので、**PyPy** で提出してください。盤のまわりを壁で囲んで1列にすると、速く書けます。

## 小さい例で確認

入力
```text
5 7
....Sv.
.>.....
.......
>..<.#<
^G....>
```

出力
```text
15
```

公式の例と同じです。

## コード

```python
import sys


def main():
    H, W = map(int, input().split())
    w = W + 1
    grid = ["#"] * w
    for _ in range(H):
        grid += list(sys.stdin.readline().strip()) + ["#"]
    grid += ["#"] * w
    wall = bytearray(1 if c not in ".SG" else 0 for c in grid)
    step = {">": 1, "<": -1, "v": w, "^": -w}
    for i, c in enumerate(grid):
        if c in step:
            d = step[c]
            j = i + d
            while grid[j] == ".":
                wall[j] = 1
                j += d
    start, goal = grid.index("S"), grid.index("G")
    wall[start] = 1
    now = [start]
    distance = 0
    while now:
        distance += 1
        following = []
        for i in now:
            for j in (i + 1, i - 1, i + w, i - w):
                if not wall[j]:
                    if j == goal:
                        print(distance)
                        return
                    wall[j] = 1
                    following.append(j)
        now = following
    print(-1)


main()
```

計算量：O(HW)

## 間違えやすいところ

- 印を付けたマスで視線を止めてはいけません。ほかの人の視線は重なって進みます。

## 覚えておきたいこと

入れないマスは、**先に全部調べて壁にしておく**と、普通の迷路になる。
