# ABC393 F - Prefix LIS Query

[問題ページ](https://atcoder.jp/contests/abc393/tasks/abc393_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最長増加部分列の表を、質問の時点で見る**

## 問題の要約

数列 A があります。質問 (R, X) に対して、A の先頭 R 個から、X 以下の数だけを使った、最長の増加部分列の長さを答えてください。

- N, Q ≤ 2×10^5

## 考え方

最長増加部分列を求めるとき、

`tail[k]` = 長さ k + 1 の増加部分列の、最後の数の最小

という表を作っていきます。この表はいつも小さい順に並んでいます。

先頭 R 個まで見たときの tail を使うと、「X 以下の数だけを使う長さ k + 1 の増加部分列がある」ことは、`tail[k] ≤ X` と同じです（増加列なので、最後の数が X 以下なら全部 X 以下）。

だから、答えは、「tail の中の X 以下の個数」で、**二分探索**ですぐに分かります。

質問を R の順にまとめておき、A を1つずつ見ながら答えます。

## 小さい例で確認

入力
```text
4 3
2 4 1 3
2 3
4 3
4 5
```

出力
```text
1
2
2
```

先頭4個では、(2,3) などの長さ 2 です。

## コード

```python
import sys
from bisect import bisect_left, bisect_right
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(map(int, input().split()))
queries = [[] for _ in range(N)]
for i in range(Q):
    r, x = map(int, input().split())
    queries[r - 1].append((x, i))
ans = [0] * Q
tail = []
for r in range(N):
    p = bisect_left(tail, A[r])
    if p == len(tail):
        tail.append(A[r])
    else:
        tail[p] = A[r]
    for x, i in queries[r]:
        ans[i] = bisect_right(tail, x)
print("\n".join(map(str, ans)))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 「狭義」の増加なので、表を直すときは `bisect_left` を使います。

## 覚えておきたいこと

「先頭 R 個」の質問は、**R の順に並べて**、途中の表で答える。
