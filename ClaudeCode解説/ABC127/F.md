# ABC127 F - Absolute Minima

[問題ページ](https://atcoder.jp/contests/abc127/tasks/abc127_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：中央値を保つ2つのヒープ**

## 問題の要約

関数 f(x) = 0 から始めて、次の質問に答えてください。

- `1 a b`：f(x) に `|x − a| + b` を足す
- `2`：f(x) を最小にする x（複数あれば最小のもの）と、そのときの値を答える

- Q ≤ 2×10^5

## 考え方

### 最小になるのは中央値

`|x − a|` の合計は、x が a たちの**中央値**のとき最小です。個数が偶数なら、真ん中の2つの小さい方が、最小の x です。b は全部足しておくだけです。

### 2つのヒープで中央値を保つ

- `left`：小さい方の半分（一番大きいものをすぐ取り出せる）
- `right`：大きい方の半分（一番小さいものをすぐ取り出せる）

いつも `left` の個数が `right` と同じか、1個多い状態にします。すると、中央値は `left` の一番大きい数です。

### 最小値

`(right の合計 − 中央値 × 個数) + (中央値 × 個数 − left の合計)` です。左右の合計を持っておけば、すぐに計算できます。

Python の `heapq` は小さい方しか取り出せないので、`left` には符号を変えた数を入れます。

## 小さい例で確認

入力
```text
4
1 4 2
2
1 1 -8
2
```

出力
```text
4 2
1 -3
```

1回目は a = 4 で最小値 2。2回目は中央値が 1 で、|1−4| + 0 + (2−8) = −3 です。

## コード

```python
import sys
from heapq import heappush, heappushpop
input = sys.stdin.readline

left, right = [], []  # left は符号を変えて入れる
sum_left = sum_right = 0
sum_b = 0

for _ in range(int(input())):
    query = list(map(int, input().split()))
    if query[0] == 1:
        a, b = query[1], query[2]
        sum_b += b
        if len(left) == len(right):  # left を1個増やす
            x = heappushpop(right, a)
            sum_right += a - x
            heappush(left, -x)
            sum_left += x
        else:  # right を1個増やす
            x = -heappushpop(left, -a)
            sum_left += a - x
            heappush(right, x)
            sum_right += x
    else:
        m = -left[0]  # 中央値
        cost = (m * len(left) - sum_left) + (sum_right - m * len(right))
        print(m, cost + sum_b)
```

計算量：O(Q log Q)

## 間違えやすいところ

- 新しい数を直接入れるのではなく、いったん反対側に入れて、押し出された数を移すと、大小の順番が崩れません。

## 覚えておきたいこと

増えていくデータの中央値は、**2つのヒープ**で保つ。
