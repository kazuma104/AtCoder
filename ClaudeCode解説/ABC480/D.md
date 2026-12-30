# ABC480 D - Concatenation of Prefixes

[問題ページ](https://atcoder.jp/contests/abc480/tasks/abc480_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：三角形の番号から、行と位置を求める**

## 問題の要約

数列 A から、(A_1), (A_1, A_2), (A_1, A_2, A_3), … を順につなげて、長さ N(N+1)/2 の数列 B を作ります。Q 個の質問ごとに、B_L 〜 B_R の合計を答えてください。

- N, Q ≤ 10^5

## 考え方

「B の先頭から x 個の合計」 F(x) が分かれば、答えは `F(R) − F(L − 1)` です。

B の i 個目のかたまりの終わりは `i (i + 1) ÷ 2` 番目です。x 個の中に、かたまりが全部入っているのは、`i (i + 1) ÷ 2 ≤ x` となる最大の i 個です。残りの `x − i (i + 1) ÷ 2` 個は、A の先頭からの続きです。

- `P[k]` = A の先頭 k 個の合計
- `PP[i]` = `P[1] + … + P[i]` = 先頭 i 個のかたまりの合計

とすると、`F(x) = PP[i] + P[残り]` です。i は、かたまりの終わりの場所のリストで、**二分探索**します。

## 小さい例で確認

入力
```text
3 2
1 2 3
2 5
6 6
```

出力
```text
6
3
```

B = 1, 1, 2, 1, 2, 3 です。

## コード

```python
import sys
from bisect import bisect_right
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
P = [0] + list(accumulate(data[2:2 + N]))
PP = list(accumulate(P))
ends = [i * (i + 1) // 2 for i in range(N + 1)]


def F(x):
    i = bisect_right(ends, x) - 1
    return PP[i] + P[x - ends[i]]


for l, r in zip(data[2 + N::2], data[3 + N::2]):
    print(F(r) - F(l - 1))
```

計算量：O(N + Q log N)

## 間違えやすいところ

- B を本当に作ると、50 億個になります。

## 覚えておきたいこと

くり返しのある長い列は、**かたまりの合計 + はんぱ**で、先頭からの合計を求める。
