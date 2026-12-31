# ABC020 C - 壁抜け

[問題ページ](https://atcoder.jp/contests/abc020/tasks/abc020_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二分探索 + ダイクストラ法**

## 問題の要約

迷路で、白マスへの移動は1秒、黒マスへの移動は x 秒かかります。S から G へ T 秒以内に着けるような、最大の整数 x を求めてください。

- H, W ≤ 10、T ≤ 10^9

## 考え方

### x を決めれば簡単

x が決まっていれば、最短時間は**ダイクストラ法**で求められます。

### x は二分探索で決める

x が大きいほど時間は長くなります。つまり「ある値までは間に合い、それより大きいと間に合わない」という形です。境目は**二分探索**で見つけられます。

- `ok`：間に合うと分かっている x（最初は 1）
- `ng`：間に合わないと分かっている x（最初は T。黒を1回以上通り、ほかに1秒以上かかるため）

真ん中を試して範囲を半分にしていけば、約30回で決まります。

## 小さい例で確認

入力
```text
2 3 10
S##
.#G
```

出力
```text
8
```

どの道でも黒を1回以上通ります。一番黒が少ない道は、黒1回と白2回（下→右→右）です。x + 2 ≤ 10 なので x = 8 です。

## コード

```python
import heapq

H, W, T = map(int, input().split())
grid = [input() for _ in range(H)]
for i in range(H):
    for j in range(W):
        if grid[i][j] == "S":
            start = (i, j)
        if grid[i][j] == "G":
            goal = (i, j)


def shortest(x):
    # 黒マスに x 秒かかるときの、S から G への最短時間
    dist = {start: 0}
    heap = [(0, start)]
    while heap:
        d, (i, j) = heapq.heappop(heap)
        if (i, j) == goal:
            return d
        if d > dist[(i, j)]:
            continue
        for ni, nj in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= ni < H and 0 <= nj < W:
                nd = d + (x if grid[ni][nj] == "#" else 1)
                if nd < dist.get((ni, nj), float("inf")):
                    dist[(ni, nj)] = nd
                    heapq.heappush(heap, (nd, (ni, nj)))


ok, ng = 1, T
while ng - ok > 1:
    mid = (ok + ng) // 2
    if shortest(mid) <= T:
        ok = mid
    else:
        ng = mid
print(ok)
```

計算量：O(HW log(HW) × log T)

## 間違えやすいところ

- 移動時間は「移動**先**」のマスの色で決まります。
- 黒の移動は1秒ではないので、普通の BFS では正しく求まりません。

## 覚えておきたいこと

「条件を満たす最大の x」は、**x を決めて判定 + 二分探索**。
