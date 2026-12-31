# ABC234 D - Prefix K-th Max

[問題ページ](https://atcoder.jp/contests/abc234/tasks/abc234_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きいK個だけを持つヒープ**

## 問題の要約

順列 P の先頭 i 個の中で K 番目に大きい値を、i = K, K+1, …, N について答えてください。

- N ≤ 5×10^5

## 考え方

いつも「今までで**大きい方の K 個**」だけを**ヒープ**に入れておきます。K 番目に大きい値は、その中の**最小**なので、すぐに分かります。

新しい数が来たら、ヒープに入れてから最小を1つ取り出します。これで、また大きい K 個になります。

## 小さい例で確認

入力
```text
3 2
1 2 3
```

出力
```text
1
2
```

{1,2} の2番目は 1、{1,2,3} の2番目は 2 です。

## コード

```python
from heapq import heapify, heappushpop

N, K = map(int, input().split())
P = list(map(int, input().split()))
heap = P[:K]
heapify(heap)
answer = [heap[0]]
for p in P[K:]:
    heappushpop(heap, p)  # 入れてから、最小を取り出す
    answer.append(heap[0])
print("\n".join(map(str, answer)))
```

計算量：O(N log K)

## 間違えやすいところ

- 毎回並べ替えると、N 回の並べ替えで間に合いません。

## 覚えておきたいこと

「K 番目に大きい値」は、**大きい K 個だけのヒープ**の最小。
