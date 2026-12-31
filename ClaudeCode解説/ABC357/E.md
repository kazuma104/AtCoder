# ABC357 E - Reachability in Functional Graph

[問題ページ](https://atcoder.jp/contests/abc357/tasks/abc357_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：輪に入るまでは、次の頂点の答え + 1**

## 問題の要約

N 頂点のそれぞれから、辺がちょうど1本ずつ出ています（i → a_i）。「u から v に行ける」組 (u, v) は何個ありますか（u = v も含む）。

- N ≤ 2×10^5

## 考え方

どの頂点から始めても、最後には必ず**輪**に入ります。

- 輪の中の頂点：行けるのは、その輪の頂点全部。個数は輪の長さ
- 輪の外の頂点 v：行けるのは、自分と、`a_v` から行ける頂点。個数は `（a_v の個数） + 1`

### 計算の順番

1. 入ってくる辺が 0 本の頂点を、順に取り除いていく（トポロジカルソート）。取り除けずに残った頂点が、輪の中の頂点
2. 残った頂点で輪をたどり、長さを求める
3. 取り除いた頂点を、**逆の順番**に見て、`（次の頂点の個数） + 1` を計算する

## 小さい例で確認

入力
```text
4
2 1 1 4
```

出力
```text
8
```

1, 2 は2個ずつ、3 は3個、4 は1個です。

## コード

```python
N = int(input())
A = [int(a) - 1 for a in input().split()]
degree = [0] * N
for a in A:
    degree[a] += 1
order = [v for v in range(N) if degree[v] == 0]
for v in order:
    a = A[v]
    degree[a] -= 1
    if degree[a] == 0:
        order.append(a)
reach = [0] * N
for s in range(N):
    if degree[s] > 0 and reach[s] == 0:  # まだ見ていない輪
        cycle = [s]
        v = A[s]
        while v != s:
            cycle.append(v)
            v = A[v]
        for v in cycle:
            reach[v] = len(cycle)
for v in reversed(order):
    reach[v] = reach[A[v]] + 1
print(sum(reach))
```

計算量：O(N)

## 間違えやすいところ

- 自分から自分へは、いつも行けると数えます。

## 覚えておきたいこと

1つずつ出ていくグラフは、**輪とそこに向かう木**。輪を求めてから、外側へ計算する。
