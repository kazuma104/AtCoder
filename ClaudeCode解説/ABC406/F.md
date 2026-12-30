# ABC406 F - Compare Tree Weights

[問題ページ](https://atcoder.jp/contests/abc406/tasks/abc406_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分木は、オイラーツアーの区間**

## 問題の要約

木の頂点の重みが、最初は全部 1 です。「頂点 x の重みを w 増やす」「辺 y を切ってできる2つの部分の、重みの差を答える」を Q 回行ってください。

- N, Q ≤ 3×10^5

## 考え方

頂点 1 を根とします。辺を切ると、片方は「子の側の頂点の**部分木**」です。その重みを s、全体を total とすると、答えは `|total − 2s|` です。

部分木の重みを速く求めるために、深さ優先探索で訪れた順に番号を付けます（**オイラーツアー**）。すると、部分木の頂点は、番号が連続した区間になります。

だから、「1点に足す」「区間の合計」の問題になり、**BIT** で O(log N) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
6
1 2
1 3
2 4
4 5
4 6
5
2 1
1 1 3
2 1
1 4 10
2 5
```

出力
```text
2
1
17
```

1つ目は {2, 4, 5, 6} と {1, 3} で 4 − 2 = 2 です。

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
    enter = [0] * (N + 1)  # 訪れた順番（1 から）
    size = [1] * (N + 1)
    parent = [0] * (N + 1)
    order = []
    stack = [1]
    while stack:
        v = stack.pop()
        order.append(v)
        enter[v] = len(order)
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                stack.append(u)
    for v in reversed(order):
        size[parent[v]] += size[v]
    bit = [i & -i for i in range(N + 1)]  # 最初は全部 1
    total = N
    p = 2 * N - 1
    out = []
    j = p + 1
    for _ in range(data[p]):
        if data[j] == 1:
            i, w = enter[data[j + 1]], data[j + 2]
            j += 3
            total += w
            while i <= N:
                bit[i] += w
                i += i & -i
        else:
            y = data[j + 1]
            j += 2
            u, v = data[2 * y - 1], data[2 * y]
            if parent[u] == v:
                v = u  # v を子の側にする
            s = 0
            i = enter[v] + size[v] - 1
            while i:
                s += bit[i]
                i &= i - 1
            i = enter[v] - 1
            while i:
                s -= bit[i]
                i &= i - 1
            out.append(abs(total - 2 * s))
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 辺のどちらが子の側かを、確かめます。

## 覚えておきたいこと

「部分木の合計」は、**オイラーツアーで区間に直して BIT**。
