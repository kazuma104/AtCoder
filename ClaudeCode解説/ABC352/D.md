# ABC352 D - Permutation Subsequence

[問題ページ](https://atcoder.jp/contests/abc352/tasks/abc352_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：場所の列の、長さ K の窓**

## 問題の要約

1〜N の並べ替え P から、値が「連続する K 個の整数」になるように K 個を選びます。選んだものの、一番右と一番左の場所の差の最小を求めてください。

- N ≤ 2×10^5

## 考え方

値 v がある場所を `pos[v]` とします。連続する整数 `a, a+1, …, a+K−1` を選ぶと決めれば、場所は `pos[a], …, pos[a+K−1]` に決まります。

だから、pos の長さ K の窓ごとに、`最大 − 最小` を求め、その最小を答えればよいです。

窓を1つずつ動かしながら最大と最小を求めるのは、両端キュー（deque）を使う**スライド最小値**で O(N) です。

## 小さい例で確認

入力
```text
4 2
2 3 1 4
```

出力
```text
1
```

値 2 と 3 は、場所 1 と 2 にあります。

## コード

```python
from collections import deque

N, K = map(int, input().split())
pos = [0] * N
for i, p in enumerate(map(int, input().split())):
    pos[p - 1] = i
small = deque()  # 場所が小さい順の候補（値の番号）
large = deque()
best = N
for v in range(N):
    while small and pos[small[-1]] > pos[v]:
        small.pop()
    small.append(v)
    while large and pos[large[-1]] < pos[v]:
        large.pop()
    large.append(v)
    if small[0] <= v - K:
        small.popleft()
    if large[0] <= v - K:
        large.popleft()
    if v >= K - 1:
        best = min(best, pos[large[0]] - pos[small[0]])
print(best)
```

計算量：O(N)

## 間違えやすいところ

- 場所の窓ではなく、値の窓を動かします。

## 覚えておきたいこと

並べ替え（順列）の問題は、**「値 → 場所」の列**に直すと見やすくなることがある。
