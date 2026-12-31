# ABC339 E - Smooth Subsequence

[問題ページ](https://atcoder.jp/contests/abc339/tasks/abc339_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値を番号にした DP を、区間最大で更新する**

## 問題の要約

数列 A の部分列（順番は変えずにいくつか選んだもの）で、隣り合う2つの差が D 以下のものの、最大の長さを求めてください。

- N, D, A_i ≤ 5×10^5

## 考え方

`dp[v]` = 今まで見た中で、最後の値が v である部分列の、最大の長さとします。

A_i を見たとき、直前の値は `A_i − D` から `A_i + D` の間ならよいので、

```
dp[A_i] = max( dp[A_i − D], …, dp[A_i + D] ) + 1
```

です。範囲の最大と、1か所の変更が必要なので、**セグメント木**を使います。

範囲に A_i 自身も入るので、新しい値は前の値以上になります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 2
3 5 1 2
```

出力
```text
3
```

3, 1, 2 が選べます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    D = data[1]
    size = 1
    while size < 500002:
        size *= 2
    tree = [0] * (2 * size)
    for a in data[2:]:
        l = max(0, a - D) + size
        r = min(500001, a + D) + 1 + size
        best = 0
        while l < r:
            if l & 1:
                if tree[l] > best:
                    best = tree[l]
                l += 1
            if r & 1:
                r -= 1
                if tree[r] > best:
                    best = tree[r]
            l >>= 1
            r >>= 1
        best += 1
        i = a + size
        while i and tree[i] < best:
            tree[i] = best
            i >>= 1
    print(tree[1])


main()
```

計算量：O(N log A)

## 間違えやすいところ

- 範囲の端が 0 より小さくなったり、表の外に出たりしないようにします。

## 覚えておきたいこと

「前の値が、ある範囲」という DP は、**値を番号にしたセグメント木**。
