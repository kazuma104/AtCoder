# ABC407 G - Domino Covering SUM

[問題ページ](https://atcoder.jp/contests/abc407/tasks/abc407_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：市松模様に分けて、重み付きの二部マッチング**

## 問題の要約

H×W のマスに整数が書かれています。ドミノを重ならないように好きなだけ置き、置かれていないマスの数の合計を最大にしてください。

- H×W ≤ 2000、−10^12 ≤ A ≤ 10^12

## 考え方

ドミノを置くと、2マスの数の和が引かれます。だから、「ドミノの下の数の合計」を**最小**にする問題です。和がマイナスになる所だけに置けばよいです。

### 二部マッチング

マスを市松模様に、白と黒に分けます。ドミノはいつも白と黒を1つずつ使うので、白と黒を組にする、**重み付きの二部マッチング**です。「どことも組にならない」ために、白のマスごとに、コスト 0 の自分専用の「空き」も用意します。すると、全部の白を必ずどこかと組にする問題になります。

### 白を1つずつ加える

白のマスを1つずつ加え、そのたびに、一番安い入れかえの列（空いている相手にたどり着くまで、組を順にずらす）を探します。マイナスのコストがあるので、マスごとに**ポテンシャル**（コストの調整の値）を持って、全部の辺を 0 以上に直してから、**ダイクストラ法**を使います（**ハンガリー法**と同じ考え方）。

空いている相手が見つかったらすぐに止めるので、多くの場合、近くのマスだけを調べて終わります。

## 小さい例で確認

入力
```text
2 2
-3 1
2 -5
```

出力
```text
0
```

何も置かないと −5 です。上の行（−3 と 1）と下の行（2 と −5）に置くと 0 になります。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    A = data[2:]
    n = H * W
    # 0 〜 n-1 はマス、n + u は白のマス u の専用の「空き」
    match = [-1] * (2 * n)  # 黒（または空き） -> 白
    p = [0] * n  # 白のポテンシャル
    q = [0] * (2 * n)  # 黒のポテンシャル
    for start in range(n):
        if (start // W + start % W) % 2:
            continue
        came = {}  # 黒 -> どの白から来たか
        dist = {}
        done = []
        heap = []
        u, d = start, 0
        while True:
            i, j = divmod(u, W)
            near = [(n + u, 0)]
            if i > 0:
                near.append((u - W, A[u] + A[u - W]))
            if i < H - 1:
                near.append((u + W, A[u] + A[u + W]))
            if j > 0:
                near.append((u - 1, A[u] + A[u - 1]))
            if j < W - 1:
                near.append((u + 1, A[u] + A[u + 1]))
            if u == start:
                p[u] = min(c - q[v] for v, c in near)
            for v, c in near:
                e = d + c - p[u] - q[v]
                if v not in dist or e < dist[v]:
                    dist[v] = e
                    came[v] = u
                    heappush(heap, (e, v))
            while True:
                d, v = heappop(heap)
                if d == dist[v]:
                    break
            if match[v] < 0:
                break
            done.append((d, v))
            dist[v] = -1  # もう決まった
            u = match[v]
        # ポテンシャルを直す
        p[start] += d
        for e, x in done:
            q[x] -= d - e
            p[match[x]] += d - e
        # 組を順にずらす
        while True:
            u = came[v]
            before = -1
            for _, x in done:
                if match[x] == u:
                    before = x
                    break
            match[v] = u
            if u == start:
                break
            v = before
    ans = sum(A)
    for v in range(n):
        if match[v] >= 0:
            ans -= A[v] + A[match[v]]
    print(ans)


main()
```

計算量：O((HW)² log(HW))（実際はもっと速い）

## 間違えやすいところ

- 置かない方がよいマスもあるので、「空き」を用意します。

## 覚えておきたいこと

マス目のドミノは**市松模様の二部マッチング**。値段があるときは、最小費用で組を作る。
