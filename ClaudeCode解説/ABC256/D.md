# ABC256 D - Union of Interval

[問題ページ](https://atcoder.jp/contests/abc256/tasks/abc256_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えて、つながる間は伸ばす**

## 問題の要約

N 個の区間 [L_i, R_i) を合わせたものを、最小の個数の区間で表してください。

- N ≤ 2×10^5

## 考え方

区間を L の小さい順に並べて、順に見ていきます。今まとめている区間を [l, r) とすると、次の区間 [L, R) について、

- L ≤ r → つながっているので、`r = max(r, R)` に伸ばす
- L > r → 離れているので、今の区間を出力し、新しく始める

## 小さい例で確認

入力
```text
3
1 3
5 6
2 4
```

出力
```text
1 4
5 6
```

[1,3) と [2,4) がつながります。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
intervals = sorted(tuple(map(int, input().split())) for _ in range(N))
l, r = intervals[0]
for a, b in intervals[1:]:
    if a <= r:
        r = max(r, b)
    else:
        print(l, r)
        l, r = a, b
print(l, r)
```

計算量：O(N log N)

## 間違えやすいところ

- [1,2) と [2,3) は、合わせて [1,3) になります（`a <= r` でつながる）。
- 中に入っている短い区間で、r が小さくならないように `max` を使います。

## 覚えておきたいこと

区間をまとめるときは、**左端の順に並べて伸ばしていく**。
