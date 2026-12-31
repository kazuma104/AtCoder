# ABC368 D - Minimum Steiner Tree

[問題ページ](https://atcoder.jp/contests/abc368/tasks/abc368_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：必要な頂点が下にも上にもある辺を数える**

## 問題の要約

木の中で、指定された K 個の頂点を全部含む、一番小さいつながった部分の頂点の個数を求めてください。

- N ≤ 2×10^5

## 考え方

木を、**指定された頂点の1つ**を根にして考えます。すると、残すべき頂点は、「自分の部分木の中に、指定された頂点が1つ以上ある頂点」です。

- 部分木に指定された頂点があれば、根とその頂点をつなぐ道の上にあるので、必要
- なければ、いらない

根からの順番の逆に見て、「部分木に指定された頂点があるか」を親へ伝え、ある頂点を数えます。

## 小さい例で確認

入力
```text
7 3
1 2
1 3
2 4
2 5
3 6
3 7
1 3 5
```

出力
```text
4
```

1, 2, 3, 5 です。

## コード

```python
import sys
input = sys.stdin.readline

N, K = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
V = list(map(int, input().split()))
need = [0] * (N + 1)
for v in V:
    need[v] = 1
root = V[0]
parent = [0] * (N + 1)
order = [root]
for v in order:
    for u in graph[v]:
        if u != parent[v]:
            parent[u] = v
            order.append(u)
for v in reversed(order):
    if need[v]:
        need[parent[v]] = 1
print(sum(need[1:]))
```

計算量：O(N)

## 間違えやすいところ

- 指定されていない頂点を根にすると、いらない根まで数えてしまうことがあります。

## 覚えておきたいこと

「指定された頂点をつなぐ部分」は、**指定された頂点を根にして**、部分木に含まれるかを見る。
