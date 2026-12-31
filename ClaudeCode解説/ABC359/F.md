# ABC359 F - Tree Degree Optimization

[問題ページ](https://atcoder.jp/contests/abc359/tasks/abc359_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次数を1つずつ、安い順に増やす**

## 問題の要約

N 頂点の木を自由に作ります。頂点 i の次数が d_i のとき、`Σ d_i² × A_i` の最小を求めてください。

- N ≤ 2×10^5

## 考え方

木の次数には、「全部 1 以上で、合計が `2(N − 1)`」という条件があります。反対に、この条件を満たせば、必ずその次数の木が作れます。

全部の次数を 1 にすると、合計は N です。だから、あと `N − 2` 回、どこかの次数を1ずつ増やします。

次数を d から d + 1 に増やすときの費用は、

```
( (d+1)² − d² ) × A = (2d + 1) × A
```

です。増やすほど高くなっていくので、毎回**一番安いもの**を選べばよいです。優先度付きキュー（heapq）を使います。

## 小さい例で確認

入力
```text
4
3 2 5 2
```

出力
```text
24
```

次数を 1, 2, 1, 2 にすると 3 + 8 + 5 + 8 = 24 です。

## コード

```python
from heapq import heapify, heapreplace

N = int(input())
A = list(map(int, input().split()))
total = sum(A)
heap = [(3 * a, a) for a in A]  # (次に増やすときの費用, A)
heapify(heap)
for _ in range(N - 2):
    cost, a = heap[0]
    total += cost
    heapreplace(heap, (cost + 2 * a, a))
print(total)
```

計算量：O(N log N)

## 間違えやすいところ

- 費用は、増やすたびに `2A` ずつ高くなります。

## 覚えておきたいこと

木の次数は、**1以上で合計 2(N−1)** なら自由。費用が増えていくものは、安い順に選ぶ。
