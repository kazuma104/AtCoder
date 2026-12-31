# ABC298 Ex - Sum of Min of Length

[問題ページ](https://atcoder.jp/contests/abc298/tasks/abc298_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：道の真ん中で木を2つに切る**

## 問題の要約

木と Q 個の質問 (L, R) があります。全部の頂点 j について、`min(j と L の距離, j と R の距離)` を合計してください。

- N, Q ≤ 2×10^5

## 考え方

L と R を結ぶ道の**真ん中の辺**で木を2つに切ると、片方の頂点は全部 L に近く、もう片方は全部 R に近くなります（同じ距離のものは、どちらでもよい）。

深い方を L とします（逆なら入れかえる）。L から道を `(距離 − 1) ÷ 2` だけ上った頂点を m とすると、**m の部分木**が L に近い側です。

### 合計を求める

先に、全部の頂点について次を求めておきます。

- `size[v]`：部分木の頂点の数
- `inner[v]`：部分木の頂点から v までの距離の合計
- `whole[v]`：全部の頂点から v までの距離の合計（根から順に計算できる）

m の部分木の外側から m までの距離の合計は `whole[m] − inner[m]` です。だから、

- L 側：`whole[L] − （外側から L まで）` = `whole[L] − (whole[m] − inner[m]) − (N − size[m]) × (L と m の距離)`
- R 側：`whole[R] − （m の部分木から R まで）` = `whole[R] − inner[m] − size[m] × (m と R の距離)`

### 上へ何個か上る

木を「重い子をたどる道」に分けて番号を付けておくと（HL 分解）、最小共通祖先も、「k 個上の頂点」も、O(log N) で求まります。

## 小さい例で確認

入力
```text
5
3 4
4 5
2 5
1 5
3
4 1
1 2
5 3
```

出力
```text
4
6
3
```

1つ目は 4, 3 が L 側、1, 5, 2 が R 側で 0+1+0+1+2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    parent = [0] * (N + 1)
    depth = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                depth[u] = depth[v] + 1
                order.append(u)
    size = [1] * (N + 1)
    inner = [0] * (N + 1)
    for v in reversed(order):
        p = parent[v]
        size[p] += size[v]
        inner[p] += inner[v] + size[v]
    whole = [0] * (N + 1)
    whole[1] = inner[1]
    # 重い子が続くように番号を付ける
    head = [0] * (N + 1)
    number = [0] * (N + 1)
    vertex = [0] * (N + 1)  # 番号 → 頂点
    head[1] = 1
    for v in order:
        if v > 1:
            whole[v] = whole[parent[v]] + N - 2 * size[v]
        vertex[number[v]] = v
        heavy = 0
        for u in graph[v]:
            if u != parent[v] and (heavy == 0 or size[u] > size[heavy]):
                heavy = u
        now = number[v] + 1
        if heavy:
            head[heavy] = head[v]
            number[heavy] = now
            now += size[heavy]
        for u in graph[v]:
            if u != parent[v] and u != heavy:
                head[u] = u
                number[u] = now
                now += size[u]

    out = []
    pos = 2 * N
    for _ in range(data[2 * N - 1]):
        L, R = data[pos], data[pos + 1]
        pos += 2
        if L == R:
            out.append(whole[L])
            continue
        if depth[L] < depth[R]:
            L, R = R, L
        u, v = L, R
        while head[u] != head[v]:
            if number[u] > number[v]:
                u = parent[head[u]]
            else:
                v = parent[head[v]]
        d = depth[L] + depth[R] - 2 * min(depth[u], depth[v])
        up = (d - 1) // 2
        # L から up だけ上る
        m = L
        k = up
        while k > depth[m] - depth[head[m]]:
            k -= depth[m] - depth[head[m]] + 1
            m = parent[head[m]]
        m = vertex[number[m] - k]
        near_l = whole[L] - (whole[m] - inner[m]) - (N - size[m]) * up
        near_r = whole[R] - inner[m] - size[m] * (d - up)
        out.append(near_l + near_r)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 浅い方から上ると、道の真ん中が最小共通祖先をこえてしまうことがあります。深い方から上ります。

## 覚えておきたいこと

「近い方までの距離」は、**道の真ん中で木を切って**、2つの部分に分ける。
