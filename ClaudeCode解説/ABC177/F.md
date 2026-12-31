# ABC177 F - I hate Shortest Path Problem

[問題ページ](https://atcoder.jp/contests/abc177/tasks/abc177_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：まとまりを右へ押す**

## 問題の要約

縦 H+1 行、横 W 列のマス目を、一番上から下へ進みます。移動は右か下です。i 行目では、列 A_i〜B_i から下に行けません。それぞれの行 k+1 に着く最小の移動回数を求めてください（一番上のどこから始めてもよい）。

- H, W ≤ 2×10^5

## 考え方

### 出発点を覚える

縦の移動は必ず k 回なので、**横の移動**を最小にします。列 c に着いたとき、出発点が右にあるほど、横の移動は少なくなります。そこで、列ごとに「できるだけ右の出発点」を覚えます。

最初は、どの列も、自分自身が出発点です。

### 1行進むとき

列 A〜B にいる人は下に行けないので、右へ動いて **B+1 列**へ行くしかありません。B+1 に集まる人の中で、出発点が一番右の人だけを残せば十分です。もし、B+1 列にもともと人がいれば、その人の出発点の方が右にあるので、その人だけを残します。

だから、行ごとに「A〜B にいる人を消し、必要なら B+1 に1人置く」という作業をします。1行で増えるのは最大1人なので、消す回数も全体で W + H 回以下です。

### 次の人・最小値を見つける

- 人のいる列は `bytearray` に印を付け、`find` で次の人を探します
- 横の移動の最小値は、ヒープで管理します。もういない人の情報は、取り出すときに捨てます

## 小さい例で確認

入力
```text
2 3
1 2
3 3
```

出力
```text
1
-1
```

1行目は列3から下りて1回。2行目は列3から下りられず、右にも行けません。

## コード

```python
import sys
from heapq import heapify, heappush, heappop
input = sys.stdin.readline

H, W = map(int, input().split())
alive = bytearray([0]) + bytearray([1]) * W + bytearray([0, 0])  # 人のいる列
start = list(range(W + 2))  # その列の人の出発点
heap = [(0, c) for c in range(1, W + 1)]  # (横の移動, 列)
heapify(heap)

for k in range(1, H + 1):
    a, b = map(int, input().split())
    last = 0
    c = alive.find(1, a, b + 1)
    while c != -1:
        alive[c] = 0
        last = c
        c = alive.find(1, c + 1, b + 1)
    if last > 0 and b + 1 <= W and not alive[b + 1]:
        # 一番右にいた人が、出発点も一番右
        alive[b + 1] = 1
        start[b + 1] = start[last]
        heappush(heap, (b + 1 - start[last], b + 1))

    while heap and not (alive[heap[0][1]] and heap[0][0] == heap[0][1] - start[heap[0][1]]):
        heappop(heap)
    print(heap[0][0] + k if heap else -1)
```

計算量：O((H + W) log W) ほど

## 間違えやすいところ

- 途中の行で止まる列は自由なので、全部の人の中の最小を答えます。

## 覚えておきたいこと

同じ場所に集まるものは、**一番良い1つだけ**を残す。
