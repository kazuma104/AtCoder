# ABC188 E - Peddler

[問題ページ](https://atcoder.jp/contests/abc188/tasks/abc188_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号順のDP**

## 問題の要約

N 個の町と、番号の小さい町から大きい町への一方通行の道があります。ある町で金を買い、道を進んで別の町で売るときの、利益の最大値を求めてください。

- N, M ≤ 2×10^5

## 考え方

町 i で売るなら、「町 i に来るまでに通れる町の中で、一番安い値段」で買いたいです。

`cheapest[i]` = i に来られる町（i 自身を除く）の、最安の値段

道は必ず小さい番号から大きい番号へ進むので、町 1 から順に計算すれば、町 i を見るときには `cheapest[i]` が決まっています。

道 i → j があるとき、`cheapest[j]` は `min(cheapest[i], A_i)` で更新できます。

## 小さい例で確認

入力
```text
3 2
5 1 3
1 2
2 3
```

出力
```text
2
```

町2で1円で買い、町3で3円で売ります。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
A = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    x, y = map(int, input().split())
    graph[x].append(y)

INF = float("inf")
cheapest = [INF] * (N + 1)
best = -INF
for i in range(1, N + 1):
    if cheapest[i] < INF:
        best = max(best, A[i] - cheapest[i])
    price = min(cheapest[i], A[i])
    for j in graph[i]:
        cheapest[j] = min(cheapest[j], price)
print(best)
```

計算量：O(N + M)

## 間違えやすいところ

- 買った町と別の町で売るので、利益がマイナスになることもあります。最初の値を 0 にしてはいけません。

## 覚えておきたいこと

道が番号の大きい方にしか進まないなら、**番号順に DP** できる。
