# ABC333 D - Erase Leaves

[問題ページ](https://atcoder.jp/contests/abc333/tasks/abc333_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番大きい部分木だけを残す**

## 問題の要約

木の「葉」を1つずつ消していきます。頂点 1 を消すまでに、最小で何回の操作が必要ですか。

- N ≤ 3×10^5

## 考え方

頂点 1 を消すには、1 が葉（つながっている辺が1本以下）になればよいです。つまり、1 につながる部分木のうち、**1つだけは残してよく**、それ以外は全部消さなければなりません。

だから、一番大きい部分木を残すのが最善です。答えは、

```
N − （1 の子の部分木の、大きさの最大）
```

です（残した部分木以外の全部と、頂点 1 自身を消す）。

## 小さい例で確認

入力
```text
9
1 2
2 3
2 4
2 5
1 6
6 7
7 8
7 9
```

出力
```text
5
```

部分木はどちらも 4 個なので、9 − 4 = 5 回です。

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
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * (N + 1)
    for v in reversed(order[1:]):
        size[parent[v]] += size[v]
    print(N - max(size[u] for u in graph[1]))


main()
```

計算量：O(N)

## 間違えやすいところ

- 頂点 1 が最初から葉なら、答えは 1 です。

## 覚えておきたいこと

「葉にしてから消す」には、**一番大きい枝を1つだけ残す**。
