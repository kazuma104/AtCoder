# ABC165 C - Many Requirements

[問題ページ](https://atcoder.jp/contests/abc165/tasks/abc165_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の数列を試す**

## 問題の要約

長さ N、1〜M の数で、だんだん小さくならない数列 A を考えます。`A_b − A_a = c` なら d 点、という条件が Q 個あります。得点の最大値を求めてください。

- N, M ≤ 10、Q ≤ 50

## 考え方

小さくならない数列は、「1〜M から、同じものを何回選んでもよい N 個の組み合わせ」と同じです。最大で `C(19, 10) = 92378` 通りしかありません。

`itertools.combinations_with_replacement` を使うと、全部を作れます。それぞれの得点を計算して、最大値を求めます。

## 小さい例で確認

入力
```text
2 3 1
1 2 2 5
```

出力
```text
5
```

(1, 3) なら差が2で、5点です。

## コード

```python
from itertools import combinations_with_replacement

N, M, Q = map(int, input().split())
rules = [tuple(map(int, input().split())) for _ in range(Q)]
best = 0
for A in combinations_with_replacement(range(1, M + 1), N):
    score = sum(d for a, b, c, d in rules if A[b - 1] - A[a - 1] == c)
    best = max(best, score)
print(best)
```

計算量：O(C(N+M−1, N) × Q)

## 間違えやすいところ

- 順番を気にせず全部作ると、10^10 通りになってしまいます。

## 覚えておきたいこと

小さくならない列は、**重複を許す組み合わせ**。
