# ABC018 C - 菱型カウント

[問題ページ](https://atcoder.jp/contests/abc018/tasks/abc018_3) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：多始点BFS**

## 問題の要約

R×C のマスに白 `o` と黒 `x` があります。大きさ K のひし形（中心からの縦横の距離の合計が K−1 以下）を、白いマスだけの場所に1つ置きます。置き方は何通りありますか。

- R, C ≤ 500

## 考え方

### 条件を言い換える

ひし形の中に黒がないとは、「**中心から一番近い黒までの距離が K 以上**」ということです。距離は、縦の差と横の差の合計です。

### 一番近い黒までの距離を全部求める

黒いマスを**全部まとめてスタート地点**（距離 0）として、BFS を1回だけ行います。黒から同時に波が広がるイメージで、各マスに最初に届いた波の距離が、一番近い黒までの距離です。

壁はないので、全部のマスを自由に通れるものとして進めます。

### 数える

ひし形が盤面からはみ出さないように、中心は端から K 番目より内側だけを調べます。その中で、距離が K 以上のマスを数えます。

## 小さい例で確認

入力
```text
3 4 2
oooo
oooo
ooox
```

出力
```text
2
```

大きさ2のひし形は十字の5マスです。中心にできるのは2行目の2列目と3列目で、どちらも十字の中に黒はありません。右下の黒までの距離は、それぞれ 3 と 2 で、K = 2 以上です。

## コード

```python
from collections import deque

R, C, K = map(int, input().split())
grid = [input() for _ in range(R)]

INF = 10**9
dist = [[INF] * C for _ in range(R)]  # 一番近い黒までの距離
queue = deque()
for i in range(R):
    for j in range(C):
        if grid[i][j] == "x":
            dist[i][j] = 0
            queue.append((i, j))

while queue:
    i, j = queue.popleft()
    for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
        if 0 <= ni < R and 0 <= nj < C and dist[ni][nj] == INF:
            dist[ni][nj] = dist[i][j] + 1
            queue.append((ni, nj))

count = 0
for i in range(K - 1, R - K + 1):
    for j in range(K - 1, C - K + 1):
        if dist[i][j] >= K:
            count += 1
print(count)
```

計算量：O(RC)

## 間違えやすいところ

- 中心ごとにひし形の中を全部調べると、最悪で数十億回になります。
- 黒が1つもない場合は、距離が無限大のままです。そのまま「K 以上」と判定されるので正しく数えられます。

## 覚えておきたいこと

「一番近い〜までの距離」を全部のマスで求めるなら、**〜を全部スタートにした BFS を1回**。
