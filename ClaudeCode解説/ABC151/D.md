# ABC151 D - Maze Master

[問題ページ](https://atcoder.jp/contests/abc151/tasks/abc151_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部のマスからBFS**

## 問題の要約

迷路のスタートとゴールを自由に選び、最短の移動回数を最大にしてください。

- H, W ≤ 20

## 考え方

マスは最大400個しかないので、**全部のマスをスタートにして**、1回ずつ BFS をします。

BFS で一番遠いマスまでの距離を求め、その最大値が答えです。400 × 400 = 16万回ほどの計算で済みます。

## 小さい例で確認

入力
```text
2 3
..#
#..
```

出力
```text
3
```

左上から右下まで3回です。

## コード

```python
from collections import deque

H, W = map(int, input().split())
S = [input() for _ in range(H)]


def farthest(si, sj):
    dist = {(si, sj): 0}
    queue = deque([(si, sj)])
    while queue:
        i, j = queue.popleft()
        d = dist[(i, j)]
        for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= ni < H and 0 <= nj < W and S[ni][nj] == "." and (ni, nj) not in dist:
                dist[(ni, nj)] = d + 1
                queue.append((ni, nj))
    return d  # 最後に取り出したマスが一番遠い


print(max(farthest(i, j) for i in range(H) for j in range(W) if S[i][j] == "."))
```

計算量：O((HW)²)

## 間違えやすいところ

- 角のマス同士が一番遠いとは限りません。

## 覚えておきたいこと

マスが少なければ、**全部のマスを出発点にして**よい。
