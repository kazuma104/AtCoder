# ABC277 F - Sorting a Matrix

[問題ページ](https://atcoder.jp/contests/abc277/tasks/abc277_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列は別々に考えられる**

## 問題の要約

H×W の行列があり、0 は好きな正の整数に変えられます。行の入れかえと列の入れかえを何度でも行って、左上から右下まで（1行ずつ読んで）小さい順に並べられるか判定してください。

- H × W ≤ 10^6

## 考え方

### 行の順番

行 i が行 j より上なら、行 i の全部の数が、行 j の全部の数以下でなければなりません。だから、0 以外の数の `(最小, 最大)` を行ごとに求め、小さい順に並べて、

```
前の行の最大 ≤ 次の行の最小
```

を確かめます。全部 0 の行は、どこに置いてもよいです。

### 列の順番

同じ行の中で、`a < b` なら、a の列は b の列より左になければなりません。これを「列から列への矢印」と考えて、矢印が**輪にならなければ**よいです（トポロジカルソート）。

ただし、同じ数がたくさんあると、矢印の本数が多くなりすぎます。そこで、「値ごとの区切りの頂点」を間に入れて、

```
小さい値の列たち → 区切り → 次の値の列たち
```

とすれば、矢印は多くても `2HW` 本です。0 のマスは、間の好きな数にできるので、無視します。

列の条件は行の順番に関係ないので、別々に調べればよいです。

## 小さい例で確認

入力
```text
2 2
0 3
1 2
```

出力
```text
Yes
```

行を入れかえると「1 2」「0 3」になり、0 を 2 に変えれば 1, 2, 2, 3 と並びます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    ranges = []
    graph = [[] for _ in range(W)]
    indegree = [0] * W
    for i in range(H):
        row = data[2 + i * W:2 + (i + 1) * W]
        items = sorted((a, j) for j, a in enumerate(row) if a > 0)
        if not items:
            continue
        ranges.append((items[0][0], items[-1][0]))
        before = -1  # 1 つ前の区切り
        last = items[0][0]
        group = []
        for a, j in items:
            if a != last:
                # 新しい区切りの頂点を作る
                v = len(graph)
                graph.append([])
                indegree.append(len(group))
                for c in group:
                    graph[c].append(v)
                before = v
                group = []
                last = a
            if before >= 0:
                graph[before].append(j)
                indegree[j] += 1
            group.append(j)

    ranges.sort()
    for (_, big), (small, _) in zip(ranges, ranges[1:]):
        if big > small:
            print("No")
            return
    # 輪がなければ、全部の頂点を取り出せる
    queue = [v for v in range(len(graph)) if indegree[v] == 0]
    for v in queue:
        for u in graph[v]:
            indegree[u] -= 1
            if indegree[u] == 0:
                queue.append(u)
    print("Yes" if len(queue) == len(graph) else "No")


main()
```

計算量：O(HW log W)

## 間違えやすいところ

- 同じ値の列同士は、どちらが左でもよいです。

## 覚えておきたいこと

「小さいもの全部 → 大きいもの全部」の矢印は、**間に1つ頂点を入れる**と少なくなる。
