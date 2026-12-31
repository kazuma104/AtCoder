# ABC306 E - Best Performances

[問題ページ](https://atcoder.jp/contests/abc306/tasks/abc306_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上位 K 個と、残りの2つの組に分ける**

## 問題の要約

長さ N の数列 A（最初は全部 0）の値を1つ変えるたびに、大きい方から K 個の合計を答えてください。

- N, Q ≤ 5×10^5

## 考え方

数を、「上位 K 個の組」と「残りの組」に分けて持ちます。

- 上位の組：一番**小さい**ものを取り出せるヒープ
- 残りの組：一番**大きい**ものを取り出せるヒープ

値を変えたら、その数を今の組の中で更新します（上位の組なら、合計も直す）。その後、「上位の一番小さいもの」より「残りの一番大きいもの」が大きければ、2つを入れかえます。変えたのは1つだけなので、入れかえも1回で済みます。

ヒープの途中のものは消せないので、古いものは残しておき、一番上に出てきたときに、「今の値・今の組と合っているか」を調べて、違えば捨てます。

## 小さい例で確認

入力
```text
4 2 5
1 5
2 1
3 3
4 2
2 10
```

出力
```text
5
6
8
8
15
```

最後は 10 + 5 です。

## コード

```python
import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K, Q = data[:3]
    A = [0] * N
    upper = [i < K for i in range(N)]
    # 値 * N + 番号 を 1 つの数にする
    top = list(range(K))
    rest = [-i for i in range(K, N)]
    heapify(rest)
    total = 0
    out = []
    for q in range(3, 3 + 2 * Q, 2):
        i, y = data[q] - 1, data[q + 1]
        if upper[i]:
            total += y - A[i]
            A[i] = y
            heappush(top, y * N + i)
        else:
            A[i] = y
            heappush(rest, -(y * N + i))
        # 古いものを捨てる
        while not upper[top[0] % N] or A[top[0] % N] != top[0] // N:
            heappop(top)
        while rest and (upper[-rest[0] % N] or A[-rest[0] % N] != -rest[0] // N):
            heappop(rest)
        if rest and -rest[0] > top[0]:
            a, b = heappop(top), -heappop(rest)
            upper[a % N], upper[b % N] = False, True
            heappush(top, b)
            heappush(rest, -a)
            total += b // N - a // N
        out.append(total)
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log N)

## 間違えやすいところ

- K = N のとき、残りの組は空です。

## 覚えておきたいこと

「上位 K 個の合計」は、**2つのヒープ**で境目を管理する。
