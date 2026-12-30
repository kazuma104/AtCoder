# ABC086 D - Checker

[問題ページ](https://atcoder.jp/contests/abc086/tasks/arc089_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二次元累積和**

## 問題の要約

マス目を、1辺 K の市松模様（K×K の白と黒が交互）で塗ります。「マス (x, y) を白（黒）にしたい」という希望が N 個あるとき、最大でいくつ叶えられますか。

- N ≤ 10^5、K ≤ 1000、座標は 10^9 まで

## 考え方

### 座標を小さくまとめる

模様は、縦横とも 2K マスごとに繰り返します。だから、座標は 2K で割った余りだけを考えればよいです。

### 白の希望を黒に変える

「(x, y) を白に」は「(x+K, y) を黒に」と同じ意味です。K マスずらすと色が反対になるからです。これで、全部の希望が黒にそろいます。

さらに、黒の正方形は (x, y) と (x+K, y+K) の両方にあるので、`x ≥ K` のものを斜めにずらして、x を 0〜K−1 にまとめられます。ここでは分かりやすく、2K×2K の表のまま数えます。

### 模様のずらし方を全部試す

模様のずらし方は 2K×2K 通りで、どの位置でも、黒い正方形2つの中の希望の数が分かればよいです。numpy の累積和を使い、表を縦横に広げて、全部のずらし方をまとめて計算します。

黒が k 個叶うずらし方に対し、色を逆にした模様（横に K ずらす）もあるので、すべての位置を試せば、漏れはありません。

## 小さい例で確認

入力
```text
3 2
0 0 B
1 1 B
2 0 W
```

出力
```text
3
```

(0,0) から始まる2×2を黒にすると、(0,0), (1,1) は黒、(2,0) は白で、全部叶います。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

N, K = map(int, input().split())
size = 2 * K
table = np.zeros((size, size), dtype=np.int64)
for _ in range(N):
    x, y, c = input().split()
    x, y = int(x), int(y)
    if c == "W":  # 白の希望は、K ずらして黒の希望にする
        x += K
    table[x % size][y % size] += 1

# 端をまたぐ場合のために 2×2 枚に広げ、二次元累積和を作る
wide = np.tile(table, (2, 2))
total = np.zeros((2 * size + 1, 2 * size + 1), dtype=np.int64)
total[1:, 1:] = wide.cumsum(axis=0).cumsum(axis=1)


def squares(dx, dy):
    # 左上 (i+dx, j+dy) から K×K の正方形の合計を、全部の i, j について求める
    top = slice(dx, dx + K)
    bottom = slice(dx + K, dx + 2 * K)
    left = slice(dy, dy + size)
    right = slice(dy + K, dy + K + size)
    return total[bottom, right] - total[top, right] - total[bottom, left] + total[top, left]


# 黒い正方形は、左上と右下の2つ
print(int((squares(0, 0) + squares(K, K)).max()))
```

計算量：O(N + K²)

## 間違えやすいところ

- 白と黒の希望を別々に数えると複雑になります。片方にそろえるのがコツです。

## 覚えておきたいこと

繰り返す模様は**余り**で小さくし、範囲の合計は**二次元累積和**。
