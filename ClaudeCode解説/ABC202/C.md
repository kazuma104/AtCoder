# ABC202 C - Made Up

[問題ページ](https://atcoder.jp/contests/abc202/tasks/abc202_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数えて掛ける**

## 問題の要約

列 A, B, C があります。`A_i = B[C_j]` となる (i, j) の組は何個ありますか。

- N ≤ 10^5

## 考え方

j を1つ決めると、`B[C_j]` という値が決まります。それと同じ値が A に何個あるかが分かればよいです。

先に、A に出てくる値の個数を数えておきます。すると、j ごとに1回見るだけで済みます。

## 小さい例で確認

入力
```text
2
1 2
2 2
1 2
```

出力
```text
2
```

B[C_j] はどちらも2で、A に2は1個。1 + 1 = 2 です。

## コード

```python
from collections import Counter

N = int(input())
A = Counter(map(int, input().split()))
B = list(map(int, input().split()))
C = list(map(int, input().split()))
print(sum(A[B[c - 1]] for c in C))
```

計算量：O(N)

## 間違えやすいところ

- C の値は 1 から始まるので、リストの番号にするときは 1 を引きます。

## 覚えておきたいこと

組を数えるときは、**片方の個数を先に数えて**おく。
