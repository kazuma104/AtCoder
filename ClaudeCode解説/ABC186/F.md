# ABC186 F - Rook on Grid

[問題ページ](https://atcoder.jp/contests/abc186/tasks/abc186_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1行ずつ見ながら数える**

## 問題の要約

障害物のあるマス目で、飛車が左上 (1,1) から右か下へ進みます。2手以内に行けるマスの数を求めてください。

- H, W, M ≤ 2×10^5

## 考え方

行ける方法は2つです。

- **下 → 右**：1列目を障害物まで下り、その行を障害物まで右へ進む
- **右 → 下**：1行目を障害物まで進み、その列を障害物まで下りる

両方で行けるマスを、2回数えないようにします。

### 1行ずつ数える

上から順に行を見ます。「1行目から下りてきて、まだ障害物に当たっていない列」に印を付けておきます。

- 1列目を下りて来られる行：その行の最初の障害物を列 b とすると、1 〜 b−1 列は全部行ける。b 列より右は、**印のある列**だけ行ける
- 来られない行：印のある列だけ行ける

印は障害物で消えていくので、範囲内の印の数を **BIT** で数えます。

## 小さい例で確認

入力
```text
3 3 1
2 2
```

出力
```text
8
```

(3,3) も「下 → 右」で行けるので、障害物以外の8マスです。

## コード

```python
import sys
input = sys.stdin.readline

H, W, M = map(int, input().split())
row_wall = [W + 1] * (H + 1)  # 行ごとの、最初の障害物の列
col_wall = [H + 1] * (W + 1)  # 列ごとの、最初の障害物の行
for _ in range(M):
    x, y = map(int, input().split())
    row_wall[x] = min(row_wall[x], y)
    col_wall[y] = min(col_wall[y], x)

right = row_wall[1] - 1  # 1行目で進める列の数
vanish = [[] for _ in range(H + 2)]
for y in range(1, right + 1):
    vanish[col_wall[y]].append(y)

tree = [0] + [i & -i for i in range(1, W + 1)]  # 全部 1 の BIT
marks = right  # 1〜right 列の印の数

ans = 0
for x in range(1, H + 1):
    for y in vanish[x]:  # 障害物に当たった列の印を消す
        marks -= 1
        while y <= W:
            tree[y] -= 1
            y += y & -y
    if x < col_wall[1]:
        free = row_wall[x] - 1
        ans += free
        if free < right:
            left = 0  # 1〜free 列の印の数
            i = free
            while i > 0:
                left += tree[i]
                i -= i & -i
            ans += marks - left
    else:
        ans += marks
print(ans)
```

計算量：O((H + W) log W + M)

## 間違えやすいところ

- 2つの方法の合計から、重なりを引き忘れないようにします。

## 覚えておきたいこと

2つの範囲の「どちらか」は、**片方 + もう片方だけの分**で数える。
