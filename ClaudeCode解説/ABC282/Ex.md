# ABC282 Ex - Min + Sum

[問題ページ](https://atcoder.jp/contests/abc282/tasks/abc282_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番小さい場所で分けて、短い方だけを試す**

## 問題の要約

数列 A, B について、`min(A_l〜A_r) + (B_l + … + B_r) ≤ S` となる区間 (l, r) の個数を求めてください。

- N ≤ 2×10^5、B_i ≥ 0

## 考え方

### 最小値の場所で分ける

A の最小値の場所 m ごとに、「m が最小になる区間」を数えます。左右にどこまで伸ばせるか（自分より小さい数の手前まで）を `(L, R)` とすると、`L < l ≤ m ≤ r < R` です。

m を決めると A_m は決まるので、条件は `B の合計 ≤ S − A_m` です。B は 0 以上なので、累積和は増えていきます。だから、

- l を決めると、条件に合う最大の r が**二分探索**で分かる
- r を決めると、条件に合う最小の l が二分探索で分かる

### 短い方だけを試す

l を全部試すか、r を全部試すかを、**短い方**にします。すると、試す回数は全体で `N log N` 回以下になります。

（理由：ある場所が「短い方」に入るたびに、その場所がいる範囲の長さは2倍以上になるから。）

## 小さい例で確認

入力
```text
3 5
3 1 4
2 1 3
```

出力
```text
4
```

[1,1] は 3+2、[2,2] は 1+1、[1,2] は 1+3、[2,3] は 1+4 で 5 以下です。[3,3] と [1,3] は 7 です。

## コード

```python
from bisect import bisect_left, bisect_right
from itertools import accumulate


def main():
    N, S = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    total = [0] + list(accumulate(B))
    # 左は「自分以下」、右は「自分より小さい」手前まで
    left = [-1] * N
    right = [N] * N
    stack = []
    for i in range(N):
        while stack and A[stack[-1]] > A[i]:
            right[stack.pop()] = i
        if stack:
            left[i] = stack[-1]
        stack.append(i)

    ans = 0
    for m in range(N):
        L, R = left[m], right[m]
        rest = S - A[m]
        if rest < 0:
            continue
        if m - L <= R - m:  # l を全部試す
            for l in range(L + 1, m + 1):
                # total[r + 1] <= rest + total[l]
                ans += bisect_right(total, rest + total[l], m + 1, R + 1) - (m + 1)
        else:  # r を全部試す
            for r in range(m, R):
                # total[l] >= total[r + 1] - rest
                ans += m + 1 - bisect_left(total, total[r + 1] - rest, L + 1, m + 1)
    print(ans)


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- 同じ値の最小値が2つあるとき、2回数えないように、片方の側だけ「同じ値」で止めます。

## 覚えておきたいこと

区間の最小値の問題は、**最小の場所で分けて、短い方だけを試す**と `N log N` になる。
