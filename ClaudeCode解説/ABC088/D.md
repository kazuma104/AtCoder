# ABC088 D - Grid Repainting

[問題ページ](https://atcoder.jp/contests/abc088/tasks/abc088_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：BFS**

## 問題の要約

白と黒のマス目で、左上から右下まで白いマスだけを通って行きます。行ける状態を保ったまま、白いマスを最大何個、黒に変えられますか。行けないなら −1 です。

- H, W ≤ 50

## 考え方

できるだけ多く黒にするには、**通る道のマスだけを白で残す**のがよいです。残すマスを少なくしたいので、**最短の道**を選びます。

最短距離が d（移動回数）なら、道のマスは d+1 個です。

```
答え = 白いマスの数 − (d + 1)
```

最短距離は BFS で求めます。

## 小さい例で確認

入力
```text
3 3
...
.#.
...
```

出力
```text
3
```

白は8個。最短の道は4回の移動で、5マス使います。8−5 = 3 です。

## コード

```python
from collections import deque

H, W = map(int, input().split())
s = [input() for _ in range(H)]

dist = [[-1] * W for _ in range(H)]
dist[0][0] = 0
queue = deque([(0, 0)])
while queue:
    i, j = queue.popleft()
    for y, x in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
        if 0 <= y < H and 0 <= x < W and s[y][x] == "." and dist[y][x] == -1:
            dist[y][x] = dist[i][j] + 1
            queue.append((y, x))

goal = dist[H - 1][W - 1]
if goal == -1:
    print(-1)
else:
    white = sum(row.count(".") for row in s)
    print(white - (goal + 1))
```

計算量：O(HW)

## 間違えやすいところ

- マスの数は、移動回数より1つ多いです。

## 覚えておきたいこと

「最大限取り除く」は「**最小限残す**」と言い換える。
