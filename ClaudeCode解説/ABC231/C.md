# ABC231 C - Counting 2

[問題ページ](https://atcoder.jp/contests/abc231/tasks/abc231_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えて二分探索**

## 問題の要約

N 人の生徒の身長が分かっています。質問ごとに、身長が x 以上の人数を答えてください。

- N, Q ≤ 2×10^5

## 考え方

身長を小さい順に並べておけば、「x 未満の人数」が**二分探索**（`bisect_left`）ですぐに分かります。

`N − (x 未満の人数)` が答えです。

## 小さい例で確認

入力
```text
3 2
100 160 130
120
200
```

出力
```text
2
0
```

120 以上は 130 と 160 の2人です。

## コード

```python
import sys
from bisect import bisect_left
input = sys.stdin.readline

N, Q = map(int, input().split())
A = sorted(map(int, input().split()))
for _ in range(Q):
    print(N - bisect_left(A, int(input())))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 「x 以上」なので `bisect_left` を使います（`bisect_right` だと「x より大きい」になる）。

## 覚えておきたいこと

「○以上は何個？」は、**並べ替えて二分探索**。
