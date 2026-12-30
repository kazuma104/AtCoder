# ABC482 E - Diameter Endpoint Colors

[問題ページ](https://atcoder.jp/contests/abc482/tasks/abc482_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直径の中心から見て、違う枝の同じ色を数える**

## 問題の要約

N 頂点の木の頂点に色が塗られています。距離が木の直径と等しくて、色が同じ2頂点の組の個数を求めてください。

- N ≤ 2×10^5

## 考え方

直径（一番長い道）は、どれも**同じ中心**を通ります。

- 直径 D が偶数：中心は頂点。中心からの距離が D ÷ 2 の頂点同士で、中心から見て**違う枝**にある組が、ちょうど距離 D
- D が奇数：中心は辺。辺の両側で、近い方のはしからの距離が (D − 1) ÷ 2 の頂点同士の組

どちらも、「枝ごとに、一番遠い頂点の色の個数を数え、違う枝の組を数える」ことになります。

色 c の個数が、枝ごとに x_1, x_2, … なら、違う枝の組は、順に足しながら `（今までの合計） × x_i` を足していけば求まります。

### 中心の見つけ方

幅優先探索を2回行うと、直径の両はしが分かります。1つのはしから、もう1つのはしへの道をたどり、真ん中を取ります。

## 小さい例で確認

入力
```text
4
1 2
1 3
1 4
5 5 5 1
```

出力
```text
1
```

距離 2 の組は (2, 3), (2, 4), (3, 4) で、色が同じなのは (2, 3) です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        graph[data[i]].append(data[i + 1])
        graph[data[i + 1]].append(data[i])
    C = [0] + data[2 * N - 1:]

    def search(s, block):  # s から block を通らずに広げる
        parent = {s: block}
        depth = {s: 0}
        order = [s]
        for v in order:
            for u in graph[v]:
                if u != parent[v]:
                    parent[u] = v
                    depth[u] = depth[v] + 1
                    order.append(u)
        return order, parent, depth

    a = search(1, 0)[0][-1]
    order, parent, depth = search(a, 0)
    path = [order[-1]]
    while path[-1] != a:
        path.append(parent[path[-1]])
    D = len(path) - 1
    m = path[D // 2]
    if D % 2 == 0:
        branches = [(u, m) for u in graph[m]]
        need = D // 2 - 1
    else:
        n = path[D // 2 + 1]
        branches = [(m, n), (n, m)]
        need = D // 2
    count = {}  # 前の枝までの、色ごとの個数
    ans = 0
    for s, block in branches:
        order, parent, depth = search(s, block)
        colors = [C[v] for v in order if depth[v] == need]
        for c in colors:
            ans += count.get(c, 0)
        for c in colors:
            count[c] = count.get(c, 0) + 1
    print(ans)


main()
```

計算量：O(N)

## 間違えやすいところ

- 同じ枝の中の2頂点は、中心を通らないので、直径より近くなります。

## 覚えておきたいこと

直径の問題は、**中心を求めて、枝ごとに**考える。
