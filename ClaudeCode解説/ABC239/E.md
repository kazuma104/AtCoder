# ABC239 E - Subtree K-th Max

[問題ページ](https://atcoder.jp/contests/abc239/tasks/abc239_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上位20個だけを持って上がる**

## 問題の要約

根付き木の頂点に数が書かれています。質問ごとに、頂点 V の部分木の中で K 番目に大きい数を答えてください。

- N, Q ≤ 10^5、**K ≤ 20**

## 考え方

K が 20 以下なので、それぞれの頂点について、部分木の中の**大きい方から 20 個だけ**を持っておけば十分です。

葉から根へ向かって、子のリストを全部合わせ、大きい順に並べて、上位 20 個だけを残します。

質問には、リストの K 番目を答えるだけです。

## 小さい例で確認

入力
```text
3 2
5 1 9
1 2
1 3
1 2
3 1
```

出力
```text
5
9
```

全体は 9, 5, 1 なので、2番目は 5 です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
X = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

parent = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            order.append(to)

top = [[x] for x in X]
for v in reversed(order):
    top[v].sort(reverse=True)
    del top[v][20:]
    p = parent[v]
    top[p] += top[v]

for _ in range(Q):
    v, k = map(int, input().split())
    print(top[v][k - 1])
```

計算量：O(N × 20 log N + Q)

## 間違えやすいところ

- 部分木の全部の数を持つと、まっすぐな木のときに O(N²) になります。

## 覚えておきたいこと

「上位 K 個」で K が小さいなら、**K 個だけ持って合わせていく**。
