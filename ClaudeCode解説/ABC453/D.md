# ABC453 D - Go Straight

[問題ページ](https://atcoder.jp/contests/abc453/tasks/abc453_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「どの向きで来たか」も状態にする**

## 問題の要約

マス目を S から G まで動きます。`.` は自由、`#` は壁、`o` のマスでは前と同じ向きに進み続けなければならず、`x` のマスでは前と違う向きに変えなければなりません。行けるなら、動き方を1つ出力してください（5×10^6 回以下）。

- H, W ≤ 1000

## 考え方

次に動ける向きは、「今のマス」と「直前の動きの向き」で決まります。だから、`(マス, 来た向き)` を1つの**状態**と考えて、幅優先探索をします。状態は `4 × 10^6` 個です。

最短の動き方は、同じ状態を2回通らないので、`4 × 10^6` 回以下になり、条件の `5 × 10^6` に入ります。

どの状態から来たかを覚えておき、G に着いたら、逆にたどって動き方を作ります。直前の状態のマスは、「来た向きの逆」に1つもどったマスなので、覚えるのは直前の**向き**だけで済みます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 4
S.x#
.oo.
#.G.
```

出力
```text
Yes
RDDR
```

2 行 2 列目は o なので、来た向きのまま、下へ進みます。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    H, W = int(data[0]), int(data[1])
    w = W + 1
    grid = b"#" * w + b"".join([row + b"#" for row in data[2:]]) + b"#" * w
    start, goal = grid.index(b"S"), grid.index(b"G")
    move = (-w, w, -1, 1)
    # before[4 * マス + 向き] = 直前の状態の向き（-1 はまだ、4 は出発点）
    before = [-1] * (4 * len(grid))
    queue = []
    for d in range(4):
        v = start + move[d]
        if grid[v] != 35:
            before[4 * v + d] = 4
            queue.append(4 * v + d)
    for s in queue:
        v, d = s >> 2, s & 3
        if v == goal:
            ans = []
            while d != 4:
                ans.append("UDLR"[d])
                d, v = before[4 * v + d], v - move[d]
            print("Yes")
            print("".join(reversed(ans)))
            return
        c = grid[v]
        for e in range(4):
            if (c == 111 and e != d) or (c == 120 and e == d):
                continue
            u = v + move[e]
            if grid[u] != 35 and before[4 * u + e] < 0:
                before[4 * u + e] = d
                queue.append(4 * u + e)
    print("No")


main()
```

計算量：O(H W)

## 間違えやすいところ

- x のマスでは、180 度もどるのも「向きを変える」に入ります。

## 覚えておきたいこと

次の動きが前の動きで決まるときは、**向きも状態に入れて**幅優先探索。
