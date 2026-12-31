# ABC196 D - Hanjo

[問題ページ](https://atcoder.jp/contests/abc196/tasks/abc196_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左上から順に置く**

## 問題の要約

H×W の部屋に、2×1 の畳 A 枚と、1×1 の半畳 B 枚を敷き詰めます。何通りありますか。

- HW ≤ 16

## 考え方

左上から順にマスを見て、まだ空いているマスに、次のどれかを置きます（**深さ優先探索**）。

1. 半畳
2. 横向きの畳（右のマスも使う）
3. 縦向きの畳（下のマスも使う）

いつも「空いているマスのうち一番前」に置くので、同じ敷き方を2回数えることはありません。マスは16個以下なので、全部試しても間に合います。

使ったマスの集合は、ビットで表します。

## 小さい例で確認

入力
```text
2 2 1 2
```

出力
```text
4
```

畳の置き方が、横2通り・縦2通りの4通りです。

## コード

```python
H, W, A, B = map(int, input().split())


def dfs(cell, used, a, b):
    if a < 0 or b < 0:
        return 0
    if cell == H * W:
        return 1
    if used >> cell & 1:  # もう置いてある
        return dfs(cell + 1, used, a, b)
    ways = dfs(cell + 1, used, a, b - 1)  # 半畳
    if cell % W < W - 1 and not used >> (cell + 1) & 1:  # 横向き
        ways += dfs(cell + 1, used | 1 << (cell + 1), a - 1, b)
    if cell + W < H * W:  # 縦向き
        ways += dfs(cell + 1, used | 1 << (cell + W), a - 1, b)
    return ways


print(dfs(0, 0, A, B))
```

計算量：O(3^(HW)) 以下（実際はずっと少ない）

## 間違えやすいところ

- 横向きのとき、右のマスに、上から縦向きの畳が来ていないかを調べます。

## 覚えておきたいこと

敷き詰めの数え上げは、**一番前の空きマス**から順に埋める。
