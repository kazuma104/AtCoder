# ABC377 D - Many Segments 2

[問題ページ](https://atcoder.jp/contests/abc377/tasks/abc377_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右はしごとに、左はしの下限を持つ**

## 問題の要約

N 個の区間 [L_i, R_i] があります。1 ≤ l ≤ r ≤ M で、どの [L_i, R_i] も完全には含まない [l, r] は何個ありますか。

- N, M ≤ 2×10^5

## 考え方

r を決めます。[l, r] が [L_i, R_i] を含むのは、`R_i ≤ r` かつ `l ≤ L_i` のときです。

だから、含まないためには、`R_i ≤ r` である全部の i について、`l > L_i` でなければなりません。つまり、l は「`R_i ≤ r` の中の L_i の最大」より大きい必要があります。

- `most[R]` = 右はしが R の区間の、L の最大
- r を 1 から順に増やしながら、今までの most の最大 `low` を持つ

r ごとの個数は `r − low` です。

## 小さい例で確認

入力
```text
2 4
1 2
3 4
```

出力
```text
5
```

(1,1), (2,2), (2,3), (3,3), (4,4) です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
most = [0] * (M + 1)
for _ in range(N):
    l, r = map(int, input().split())
    most[r] = max(most[r], l)
low = 0
ans = 0
for r in range(1, M + 1):
    low = max(low, most[r])
    ans += r - low
print(ans)
```

計算量：O(N + M)

## 間違えやすいところ

- 区間を1つも含まない、という条件なので、最大の L だけを見れば十分です。

## 覚えておきたいこと

区間を数える問題は、**右はしを決めて、左はしの範囲**を求める。
