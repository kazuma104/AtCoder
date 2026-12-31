# ABC202 E - Count Descendants

[問題ページ](https://atcoder.jp/contests/abc202/tasks/abc202_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行きと帰りの時刻**

## 問題の要約

根付き木で、「頂点 U の子孫（U 自身も含む）で、深さがちょうど D のものは何個か」という質問に答えてください。

- N, Q ≤ 2×10^5

## 考え方

**オイラーツアー**を使います。深さ優先探索で、頂点に入った順に番号 `start` を付けます。U の部分木の頂点は、番号が `start[U]` 以上 `end[U]` 未満の、**続いた範囲**になります。

深さごとに、頂点の番号を小さい順に並べたリストを作っておきます。質問には、深さ D のリストの中で、範囲に入るものの個数を**二分探索**で数えて答えます。

`P_i < i` なので、部分木の大きさは、番号の大きい頂点から順に親へ足すだけで求まります。番号も、親の番号から順に割り当てられます。

## 小さい例で確認

入力
```text
4
1 1 2
2
1 1
2 2
```

出力
```text
2
1
```

深さ1は頂点2と3。頂点2の子孫で深さ2は頂点4です。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

N = int(input())
P = [0, 0] + list(map(int, input().split()))
size = [1] * (N + 1)
for v in range(N, 1, -1):
    size[P[v]] += size[v]

start = [0] * (N + 1)
used = [1] * (N + 1)  # その頂点の部分木で、次に使える番号
depth = [0] * (N + 1)
for v in range(2, N + 1):
    p = P[v]
    start[v] = start[p] + used[p]
    used[p] += size[v]
    depth[v] = depth[p] + 1

numbers = [[] for _ in range(N)]
for v in range(1, N + 1):
    numbers[depth[v]].append(start[v])
for row in numbers:
    row.sort()

for _ in range(int(input())):
    u, d = map(int, input().split())
    row = numbers[d]
    print(bisect_left(row, start[u] + size[u]) - bisect_left(row, start[u]))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- D は U からの距離ではなく、根からの深さです。

## 覚えておきたいこと

部分木の質問は、**入った順の番号**を付けると範囲の質問になる。
