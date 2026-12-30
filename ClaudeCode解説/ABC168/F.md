# ABC168 F - . (Single Dot)

[問題ページ](https://atcoder.jp/contests/abc168/tasks/abc168_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：座標圧縮 + BFS**

## 問題の要約

草原に縦線 N 本、横線 M 本があり、牛は線を越えられません。(0, 0) から動ける範囲の面積を求めてください（無限なら `INF`）。

- N, M ≤ 1000、座標は ±10^9

## 考え方

### 座標圧縮

座標は大きいですが、線は最大2000本しかありません。横線の x 座標と、縦線の y 座標で平面を区切ると、最大でも `1001 × 1001` 個の部屋になります。線は全部、部屋の境目にあります。

### 通れるかどうか

隣の部屋との境目が**全部ふさがっているとき**だけ、通れません。少しでもすき間があれば通れます。

同じ直線上にある線がつながっていることもあるので、先に、重なる線（端が触れるものも含む）を1本にまとめます。まとめた線が、境目の端から端までをおおっていれば、ふさがっています。

### BFS

(0, 0) のある部屋から、通れる境目を通って広げていきます。一番外側の部屋に着いたら `INF` です。そうでなければ、着いた部屋の面積を足します。

部屋の番号を1つの数にして、番兵（外側を示す印）を使うと速く動きます。

## 小さい例で確認

入力
```text
2 2
-1 1 -1
-1 1 1
-1 -1 1
1 -1 1
```

出力
```text
4
```

2×2 の正方形に囲まれています。

## コード

```python
import sys
from bisect import bisect_left, bisect_right
from collections import defaultdict
input = sys.stdin.readline

N, M = map(int, input().split())
vertical = defaultdict(list)  # y 座標 → x の範囲
horizontal = defaultdict(list)  # x 座標 → y の範囲
for _ in range(N):
    a, b, c = map(int, input().split())
    vertical[c].append((a, b))
for _ in range(M):
    d, e, f = map(int, input().split())
    horizontal[d].append((e, f))

xs = sorted(horizontal)
ys = sorted(vertical)
H, W = len(xs) + 1, len(ys) + 1  # 部屋の数


def merge(segments):
    # 重なる線を1本にまとめる
    result = []
    for l, r in sorted(segments):
        if result and l <= result[-1][1]:
            result[-1][1] = max(result[-1][1], r)
        else:
            result.append([l, r])
    return result


# down[i*W+j]：部屋 (i, j) と (i+1, j) の間がふさがっているか
# right[i*W+j]：部屋 (i, j) と (i, j+1) の間がふさがっているか
down = bytearray(H * W)
right = bytearray(H * W)
for i, x in enumerate(xs):
    for l, r in merge(horizontal[x]):
        for j in range(bisect_left(ys, l) + 1, bisect_right(ys, r)):
            down[i * W + j] = 1
for j, y in enumerate(ys):
    for l, r in merge(vertical[y]):
        for i in range(bisect_left(xs, l) + 1, bisect_right(xs, r)):
            right[i * W + j] = 1

start = bisect_left(xs, 0) * W + bisect_left(ys, 0)
seen = bytearray(H * W)
seen[start] = 1
stack = [start]
area = 0
while stack:
    p = stack.pop()
    i, j = divmod(p, W)
    if i == 0 or i == H - 1 or j == 0 or j == W - 1:  # 外側に出た
        area = "INF"
        break
    area += (xs[i] - xs[i - 1]) * (ys[j] - ys[j - 1])
    if not down[p] and not seen[p + W]:
        seen[p + W] = 1
        stack.append(p + W)
    if not down[p - W] and not seen[p - W]:
        seen[p - W] = 1
        stack.append(p - W)
    if not right[p] and not seen[p + 1]:
        seen[p + 1] = 1
        stack.append(p + 1)
    if not right[p - 1] and not seen[p - 1]:
        seen[p - 1] = 1
        stack.append(p - 1)
print(area)
```

計算量：O(NM)

## 間違えやすいところ

- 線をまとめないと、2本の線でふさがった境目を通れると間違えてしまいます。

## 覚えておきたいこと

座標が大きくても線が少なければ、**座標圧縮**で小さなマス目にする。
