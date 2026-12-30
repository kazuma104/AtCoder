# ABC303 E - A Gift From the Stars

[問題ページ](https://atcoder.jp/contests/abc303/tasks/abc303_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：葉から数えて、3つごとに中心がある**

## 問題の要約

「中心の頂点と、k 本の辺でつながる k 個の頂点」（k ≥ 2）を、レベル k の星と呼びます。いくつかの星の、端の頂点同士（次数が1のもの）を結んでいって、1つの木ができました。もとの星のレベルを、小さい順に答えてください。

- N ≤ 2×10^5

## 考え方

木の葉（次数1の頂点）は、必ず**星の端**です。葉から進んでいくと、

```
端 → 中心 → 端 → （つなぎの辺） → 端 → 中心 → 端 → …
```

と、**3つごとに中心**が出てきます。だから、1つの葉からの距離を 0, 1, 2, … とすると、中心は距離を3で割って**1余る**頂点です。

中心の頂点には、つなぎの辺は付かないので、中心の次数がそのまま星のレベルです。

## 小さい例で確認

入力
```text
6
1 2
2 3
3 4
4 5
5 6
```

出力
```text
2 2
```

葉1からの距離で、頂点2（距離1）と頂点5（距離4）が中心です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    leaf = next(v for v in range(1, N + 1) if len(graph[v]) == 1)
    dist = [-1] * (N + 1)
    dist[leaf] = 0
    queue = [leaf]
    levels = []
    for v in queue:
        if dist[v] % 3 == 1:
            levels.append(len(graph[v]))
        for u in graph[v]:
            if dist[u] < 0:
                dist[u] = dist[v] + 1
                queue.append(u)
    print(*sorted(levels))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- つなぎの辺が付いた端の頂点は、次数が2です。中心と間違えないようにします。

## 覚えておきたいこと

木の決まった形は、**葉からの距離**で見分けられることが多い。
