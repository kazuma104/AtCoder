# ABC427 E - Wind Cleaning

[問題ページ](https://atcoder.jp/contests/abc427/tasks/abc427_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ゴミではなく、自分とマス目を動かす**

## 問題の要約

マス目に高橋くんとゴミがあります。上下左右を選ぶと、全部のゴミが同時に1マス動きます。マス目の外に出たゴミは消えます。高橋くんのマスにゴミが来ないように、全部のゴミを消す最小の回数を求めてください（できなければ −1）。

- H, W ≤ 12

## 考え方

ゴミは全部同じだけ動くので、「ゴミは動かず、**高橋くんとマス目が反対に動く**」と考えます。

今までに、ゴミが上へ最大 u、下へ最大 d、左へ最大 l、右へ最大 r だけずれたことがあるなら、残っているゴミは、もとの場所が

```
u ≤ i < H − d、 l ≤ j < W − r
```

の長方形の中のものだけです。だから、状態は `(今のずれ (x, y), u, d, l, r)` の6つの数で表せます。

- 高橋くんのマスは、ゴミから見ると `(高橋くんの行 − x, 列 − y)`。そこに残っているゴミがあれば、その状態には行けない
- 長方形の中にゴミが1つもなければ、終わり

u + d < H、l + r < W の間だけ考えればよいので、状態は数十万個以下です。**幅優先探索**で最小の回数を求めます。

## 小さい例で確認

入力
```text
3 4
#.#.
#.T.
...#
```

出力
```text
3
```

最初に上へ動かすと 1 行目の 2 つが消えます。残りも、高橋くんを避けながら合計 3 回で消せます。

## コード

```python
def main():
    H, W = map(int, input().split())
    S = [input() for _ in range(H)]
    for i in range(H):
        for j in range(W):
            if S[i][j] == "T":
                a, b = i, j
    dirt = [[c == "#" for c in row] for row in S]
    # 長方形の中のゴミの個数（累積和）
    total = [[0] * (W + 1) for _ in range(H + 1)]
    for i in range(H):
        for j in range(W):
            total[i + 1][j + 1] = total[i][j + 1] + total[i + 1][j] - total[i][j] + dirt[i][j]
    start = (0, 0, 0, 0, 0, 0)
    seen = {start}
    now = [start]
    turn = 0
    while now:
        turn += 1
        after = []
        for x, y, u, d, l, r in now:
            for x2, y2 in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                # x がマイナスなら上へのずれ
                u2, d2, l2, r2 = max(u, -x2), max(d, x2), max(l, -y2), max(r, y2)
                top, bottom, left, right = u2, H - d2, l2, W - r2
                if top >= bottom or left >= right:
                    print(turn)
                    return
                if (total[bottom][right] - total[top][right]
                        - total[bottom][left] + total[top][left] == 0):
                    print(turn)
                    return
                i, j = a - x2, b - y2
                if top <= i < bottom and left <= j < right and dirt[i][j]:
                    continue
                state = (x2, y2, u2, d2, l2, r2)
                if state not in seen:
                    seen.add(state)
                    after.append(state)
        now = after
    print(-1)


main()
```

計算量：O(状態の数)（H³W³ に小さい数を掛けたくらい）

## 間違えやすいところ

- ゴミの集合をそのまま状態にすると、多すぎます。

## 覚えておきたいこと

「全部が同じだけ動く」ときは、**動かないものを動かす**。消えるかどうかは、今までのずれの最大で決まる。
