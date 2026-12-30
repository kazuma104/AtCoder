# ABC187 E - Through Path

[問題ページ](https://atcoder.jp/contests/abc187/tasks/abc187_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：根から配る**

## 問題の要約

木の辺を1本選ぶと、木は2つに分かれます。質問ごとに、その片側の全部の頂点に x を足します。最後の全部の値を答えてください。

- N, Q ≤ 2×10^5

## 考え方

頂点 1 を根にします。辺の両端のうち、深い方を「子」とします。

- **子の側**に足す：子の部分木に x を足す
- **親の側**に足す：全体に x を足し、子の部分木から x を引く

部分木への足し算は、その根の頂点に**印（数）だけ**を付けておきます。最後に、根から順に「親の値を子に足す」ことを1回行えば、全部の頂点の値が分かります。

## 小さい例で確認

入力
```text
3
1 2
2 3
2
1 2 5
2 1 3
```

出力
```text
5
8
3
```

辺2（2-3）の2の側に5 → 1, 2。辺1（1-2）の2の側に3 → 2, 3 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
edges = []
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    edges.append((a, b))
    graph[a].append(b)
    graph[b].append(a)

parent = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            order.append(to)

value = [0] * (N + 1)
for _ in range(int(input())):
    t, e, x = map(int, input().split())
    a, b = edges[e - 1]
    if t == 2:
        a, b = b, a
    # a の側に足す
    if parent[a] == b:  # a が子
        value[a] += x
    else:  # b が子なので、全体に足して b の部分木から引く
        value[1] += x
        value[b] -= x

for v in order[1:]:
    value[v] += value[parent[v]]
print("\n".join(map(str, value[1:])))
```

計算量：O(N + Q)

## 間違えやすいところ

- 質問のたびに全部の頂点に足すと、最大で約400億回になります。

## 覚えておきたいこと

部分木への足し算は、**根に印を付けて、最後に上から配る**。
