# ABC067 D - Fennec VS. Snuke

[問題ページ](https://atcoder.jp/contests/abc067/tasks/arc078_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2点からの距離**

## 問題の要約

N 個のマスが木の形につながっています。1番は黒、N 番は白です。先手は黒の隣を黒に、後手は白の隣を白に塗ります。塗れなくなったら負けです。最善を尽くすと、どちらが勝ちますか。

- N ≤ 10^5

## 考え方

### お互いにまっすぐ近づく

1番と N 番を結ぶ道を、両方から取り合うのが最善です。相手の先に回れば、その先の部分を全部自分のものにできるからです。

### マスの分かれ方

先手が先に動くので、マス v は次のように分かれます。

- 1番からの距離 ≤ N番からの距離 → 先手のマス（同じ距離なら先手が先に着く）
- それ以外 → 後手のマス

両方から BFS で距離を求めれば、数えられます。

### 勝者

自分のマスを塗る回数が多い方が勝ちます。先手のマスが後手のマスより**多ければ**先手の勝ちです。同じ数なら、先に塗れなくなるのは先手なので、後手の勝ちです。

## 小さい例で確認

入力
```text
4
1 2
2 3
3 4
```

出力
```text
Snuke
```

2 は先手、3 は後手のマスです。先手2個、後手2個で同じなので、後手の勝ちです。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)


def distances(start):
    dist = [-1] * (N + 1)
    dist[start] = 0
    queue = deque([start])
    while queue:
        v = queue.popleft()
        for u in graph[v]:
            if dist[u] == -1:
                dist[u] = dist[v] + 1
                queue.append(u)
    return dist


black = distances(1)
white = distances(N)
first = sum(1 for v in range(1, N + 1) if black[v] <= white[v])
print("Fennec" if first > N - first else "Snuke")
```

計算量：O(N)

## 間違えやすいところ

- 距離が同じマスは、先に動く先手のものです。
- 数が同じときは後手の勝ちです。

## 覚えておきたいこと

陣取りゲームは、**どちらが先に着くか**を2回の BFS で調べる。
