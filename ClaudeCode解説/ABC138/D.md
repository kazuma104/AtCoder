# ABC138 D - Ki

[問題ページ](https://atcoder.jp/contests/abc138/tasks/abc138_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：木の累積和**

## 問題の要約

根つきの木で「頂点 p を根とする部分木の全部の頂点に x を足す」操作を Q 回行います。最後の各頂点の値を求めてください。

- N, Q ≤ 2×10^5

## 考え方

操作のたびに部分木を全部たどると、間に合いません。

まず、**頂点 p だけに x を足して**おきます。全部の操作が終わったら、根から順に「親の値を子に足す」ことを1回だけ行います。

こうすると、上の頂点に足した値が下まで伝わり、部分木全部に足したのと同じ結果になります。木の上での累積和です。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
1 5
2 10
```

出力
```text
5 15 15
```

最初は 5, 10, 0。上から伝えると 5, 15, 15 です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

value = [0] * (N + 1)
for _ in range(Q):
    p, x = map(int, input().split())
    value[p] += x

stack = [(1, 0)]  # (頂点, 親)
while stack:
    v, parent = stack.pop()
    for u in graph[v]:
        if u != parent:
            value[u] += value[v]
            stack.append((u, v))
print(*value[1:])
```

計算量：O(N + Q)

## 間違えやすいところ

- 辺がいつも「親、子」の順に書かれているとは限りません。根からたどって親を決めます。

## 覚えておきたいこと

「部分木に足す」は、**根に印をつけて、最後に上から流す**。
