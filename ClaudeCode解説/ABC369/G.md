# ABC369 G - As far as possible

[問題ページ](https://atcoder.jp/contests/abc369/tasks/abc369_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長い道から順に選ぶ**

## 問題の要約

重みつきの木で、青木さんが K 個の頂点を選び、高橋さんが頂点 1 から出て全部を通ってもどります。高橋さんは短く、青木さんは長くしたいとき、K = 1〜N のそれぞれの長さを求めてください。

- N ≤ 2×10^5

## 考え方

高橋さんの歩く長さは、「頂点 1 と、選ばれた頂点を全部つなぐ部分」の辺の合計の 2 倍です。青木さんは、この部分を一番大きくしたいです。

### 欲張りに選ぶ

1個目は、一番遠い葉を選びます。2個目は、「もう選んだ部分」から、新しく加わる長さが一番長い葉を選びます。…と、毎回一番長くのびるものを選ぶのが最善です。

### 長い道に分ける

それぞれの頂点で、「一番深い子」への道だけをつなげていくと、木はいくつかの道に分かれます（**長い道への分解**）。1つの道の長さが、選んだときに新しく加わる長さになります。

道の長さを大きい順に並べて、前から合計して 2 倍すれば、答えになります。葉の個数より K が大きいときは、もう増えません。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
1 2 3
2 3 5
```

出力
```text
16
16
16
```

葉は1つだけで、2 × 8 = 16 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v, l = map(int, input().split())
    graph[u].append((v, l))
    graph[v].append((u, l))
parent = [0] * (N + 1)
up = [0] * (N + 1)  # 親との間の長さ
order = [1]
for v in order:
    for u, l in graph[v]:
        if u != parent[v]:
            parent[u] = v
            up[u] = l
            order.append(u)
deep = [0] * (N + 1)  # v から下にのびる、一番長い道
paths = []
for v in reversed(order[1:]):
    p = parent[v]
    x = deep[v] + up[v]
    if x > deep[p]:
        deep[p], x = x, deep[p]
    if x > 0:  # 短い方は、ここで終わる道
        paths.append(x)
paths.append(deep[1])
paths.sort(reverse=True)
total = 0
for k in range(N):
    if k < len(paths):
        total += 2 * paths[k]
    print(total)
```

計算量：O(N log N)

## 間違えやすいところ

- 頂点 1 が葉（つながる辺が1本）でも、特別な扱いはいりません。

## 覚えておきたいこと

「K 個の葉でできるだけ広くおおう」は、**長い道への分解**と、大きい順の欲張り。
