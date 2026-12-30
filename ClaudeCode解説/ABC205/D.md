# ABC205 D - Kth Excluded

[問題ページ](https://atcoder.jp/contests/abc205/tasks/abc205_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：除いた後の番号で二分探索**

## 問題の要約

正の整数のうち、A_1〜A_N に含まれないものを小さい順に並べます。K 番目は何ですか（Q 回答えます）。

- N, Q ≤ 10^5

## 考え方

A_i より小さくて、A に含まれない数の個数は `A_i − i` 個です（A_i 以下の i 個を除く）。

K 番目の数の前に、A の数が j 個あるとすると、答えは `K + j` です。

j は、「`A_i − i < K` となる i の個数」です。`A_i − i` は小さい順に並んでいるので、**二分探索**で求められます。

## 小さい例で確認

入力
```text
4 2
3 5 6 7
2
5
```

出力
```text
2
9
```

含まれない数は 1, 2, 4, 8, 9, … で、5番目は9です。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(map(int, input().split()))
skipped = [a - i for i, a in enumerate(A, 1)]  # A_i より前の、残る数の個数
for _ in range(Q):
    k = int(input())
    print(k + bisect_left(skipped, k))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- `K + (K 以下の A の個数)` とすると、ずれた先にまた A の数があるときに間違えます。

## 覚えておきたいこと

「除いた後の K 番目」は、**それぞれの前に何個残るか**を計算して二分探索。
