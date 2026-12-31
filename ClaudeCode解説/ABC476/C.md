# ABC476 C - Third Largest Number

[問題ページ](https://atcoder.jp/contests/abc476/tasks/abc476_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい方の3つだけを持っておく**

## 問題の要約

数列 A について、k = 3〜N のそれぞれで、最初の k 個の中の、3 番目に大きい値を求めてください。

- N ≤ 5×10^5

## 考え方

数が増えていくとき、今の上位 3 つに入らないものが、後で上位 3 つに入ることはありません。だから、**上位 3 つだけ**を持っておけばよいです。

新しい数が来たら、4 つの中の一番小さいものを捨てます。残った中の一番小さいものが、3 番目です。

これは、**優先度付きキュー**の「入れてから、最小を取り出す」で、そのまま書けます。

## 小さい例で確認

入力
```text
5
3 1 4 1 5
```

出力
```text
1
1
3
```

(4, 3, 1) → (4, 3, 1) → (5, 4, 3) です。

## コード

```python
from heapq import heapify, heappushpop

N = int(input())
A = list(map(int, input().split()))
top = A[:3]
heapify(top)
out = [top[0]]
for a in A[3:]:
    heappushpop(top, a)
    out.append(top[0])
print("\n".join(map(str, out)))
```

計算量：O(N)

## 間違えやすいところ

- 毎回全部を並べ替えると間に合いません。

## 覚えておきたいこと

「上位 k 個」は、**k 個だけ持って、一番小さいものを捨てる**。
