# ABC360 G - Suitable Edit for LIS

[問題ページ](https://atcoder.jp/contests/abc360/tasks/abc360_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変える要素の左と右を、大きさ2以上あけてつなぐ**

## 問題の要約

数列 A の1か所を、好きな整数に変えます。最長増加部分列の長さの、最大を求めてください。

- N ≤ 2×10^5

## 考え方

変える場所を x とします。変えた要素が、増加部分列の中でどこに入るかで分けます。

- **真ん中**：x より左の l と、x より右の r の間に入る。間に整数を1つ入れるので、`A_r ≥ A_l + 2` が必要。長さは `left[l] + 1 + right[r]`
- **最後**：左の l の後ろに入る。`left[l] + 1`（l は N − 1 番目以前）
- **最初**：右の r の前に入る。`1 + right[r]`（r は 2 番目以後）

ここで、`left[i]` は i で終わる増加部分列の最長、`right[i]` は i から始まる増加部分列の最長です。

変えた要素を使わない場合の長さも、上のどれかで必ず作れます（元の最長の、一番後ろの要素を x と見ればよい）。

### 真ん中の計算

r を左から順に見て、`r − 2` 以前の l を、値の番号の場所に入れていきます。「値が A_r − 2 以下の left の最大」を、最大値の **BIT** で求めます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
3 2 2 4
```

出力
```text
3
```

1番目を 1 に変えると、1, 2, 4 です。

## コード

```python
import sys
from bisect import bisect_left, bisect_right


def lengths(A):
    tails = []
    result = []
    for a in A:
        k = bisect_left(tails, a)
        if k == len(tails):
            tails.append(a)
        else:
            tails[k] = a
        result.append(k + 1)
    return result


def main():
    N = int(sys.stdin.readline())
    A = list(map(int, sys.stdin.readline().split()))
    left = lengths(A)
    right = lengths([-a for a in reversed(A)])[::-1]
    ans = 1
    if N >= 2:
        ans = 1 + max(max(left[:-1]), max(right[1:]))
    values = sorted(set(A))
    M = len(values)
    bit = [0] * (M + 1)
    for r in range(2, N):
        l = r - 2  # 新しく使えるようになった l
        i = bisect_left(values, A[l]) + 1
        while i <= M:
            if bit[i] < left[l]:
                bit[i] = left[l]
            i += i & -i
        i = bisect_right(values, A[r] - 2)
        best = 0
        while i:
            if bit[i] > best:
                best = bit[i]
            i &= i - 1
        if best and best + 1 + right[r] > ans:
            ans = best + 1 + right[r]
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- A_l と A_r の差が 1 のときは、間に整数が入りません。

## 覚えておきたいこと

「1か所だけ変える」は、**左からの答えと右からの答え**を、変える場所でつなぐ。
