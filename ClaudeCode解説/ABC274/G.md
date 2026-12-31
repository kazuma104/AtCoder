# ABC274 G - Security Camera 3

[問題ページ](https://atcoder.jp/contests/abc274/tasks/abc274_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：縦の列か横の列のどちらかで見る**

## 問題の要約

H×W のマスに障害物があります。カメラは、置いたマスから上下左右のどれか1つの向きに、障害物の手前まで見えます。障害物のないマスを全部見るために必要なカメラの最小の台数を求めてください。

- H, W ≤ 300

## 考え方

カメラは、**障害物に区切られた列の端**に置くのが得です。すると、1台で「横に続くひとかたまり」か「縦に続くひとかたまり」を全部見ることができます。

どのマスも、横のかたまり1つと、縦のかたまり1つに入っています。マスが見えるためには、そのどちらかを選ばなければなりません。

### グラフにする

- 横のかたまりを左の頂点、縦のかたまりを右の頂点にする
- マスごとに、対応する左と右の頂点を辺で結ぶ

すると、「全部の辺について、両端の少なくとも一方を選ぶ」最小の個数を求める問題（**最小点被覆**）になります。

二部グラフでは、最小点被覆の大きさは**最大マッチング**と同じです（ケーニヒの定理）。マッチングは、**ホップクロフト・カープ法**で速く求めます。

## 小さい例で確認

入力
```text
2 3
.#.
...
```

出力
```text
3
```

下の行を1台、上の2マスをそれぞれ1台で見ます。

## コード

```python
import sys


def main():
    H, W = map(int, input().split())
    S = [input() for _ in range(H)]
    # かたまりに番号を付ける
    across = [[-1] * W for _ in range(H)]
    down = [[-1] * W for _ in range(H)]
    n = m = 0
    for i in range(H):
        for j in range(W):
            if S[i][j] == "#":
                continue
            if j > 0 and S[i][j - 1] == ".":
                across[i][j] = across[i][j - 1]
            else:
                across[i][j] = n
                n += 1
            if i > 0 and S[i - 1][j] == ".":
                down[i][j] = down[i - 1][j]
            else:
                down[i][j] = m
                m += 1
    graph = [[] for _ in range(n)]
    for i in range(H):
        for j in range(W):
            if across[i][j] >= 0:
                graph[across[i][j]].append(down[i][j])

    # 最大マッチング（ホップクロフト・カープ法）
    left = [-1] * n
    right = [-1] * m
    count = 0
    while True:
        level = [-1] * n
        queue = [v for v in range(n) if left[v] < 0]
        for v in queue:
            level[v] = 0
        found = False
        for v in queue:
            for to in graph[v]:
                u = right[to]
                if u < 0:
                    found = True
                elif level[u] < 0:
                    level[u] = level[v] + 1
                    queue.append(u)
        if not found:
            break
        pointer = [0] * n
        for s in range(n):
            if left[s] >= 0:
                continue
            path = [s]
            while path:
                v = path[-1]
                if pointer[v] == len(graph[v]):
                    path.pop()
                    if path:
                        pointer[path[-1]] += 1
                    continue
                to = graph[v][pointer[v]]
                u = right[to]
                if u < 0:  # 空いている相手が見つかった
                    for x in path:
                        y = graph[x][pointer[x]]
                        left[x] = y
                        right[y] = x
                    count += 1
                    break
                if level[u] == level[v] + 1:
                    path.append(u)
                else:
                    pointer[v] += 1
    print(count)


main()
```

計算量：O(HW√(HW))

## 間違えやすいところ

- 1マスだけのかたまりもあります。横にも縦にも頂点を作ります。

## 覚えておきたいこと

「横か縦のどちらかで覆う」は**二部グラフの最小点被覆** = 最大マッチング。
