# ABC334 D - Reindeer and Sleigh

[問題ページ](https://atcoder.jp/contests/abc334/tasks/abc334_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：必要な数の少ないソリから引く**

## 問題の要約

N 台のソリがあり、ソリ i を引くには R_i 匹のトナカイが必要です。トナカイが X 匹のとき、最大で何台引けるかを、Q 回答えてください。

- N, Q ≤ 2×10^5

## 考え方

できるだけ多くのソリを引くには、**必要な数の少ない順**に選びます。

R を小さい順に並べ、累積和 `total[k]` = 少ない方から k 台に必要な匹数、を作ります。

質問 X の答えは、`total[k] ≤ X` となる最大の k です。累積和はだんだん大きくなるので、**二分探索**で見つかります。

## 小さい例で確認

入力
```text
4 3
5 3 11 8
16
7
1000
```

出力
```text
3
1
4
```

3 + 5 + 8 = 16 です。

## コード

```python
import sys
from bisect import bisect_right
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
total = list(accumulate(sorted(data[2:2 + N])))
print("\n".join(str(bisect_right(total, x)) for x in data[2 + N:]))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 質問のたびに前から足していくと、`N × Q` になります。

## 覚えておきたいこと

「予算の中で最大の個数」は、**小さい順の累積和 + 二分探索**。
