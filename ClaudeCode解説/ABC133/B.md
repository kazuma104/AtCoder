# ABC133 B - Good Distance

[問題ページ](https://atcoder.jp/contests/abc133/tasks/abc133_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2乗のまま平方数か調べる**

## 問題の要約

D 次元の空間に N 個の点があります。距離が整数になる 2 点の組の個数を求めてください。

- N, D ≤ 10

## 考え方

距離は「差の 2 乗の合計」の平方根です。合計が平方数（整数の 2 乗）なら、距離は整数です。

全部の組を調べ、合計 s について `isqrt(s) ** 2 == s` かを見ます。整数だけで計算するので、誤差がありません。

## 小さい例で確認

入力
```text
3 2
1 2
5 5
-2 8
```

出力
```text
1
```

1 番目と 2 番目の距離が 5 です。

## コード

```python
from itertools import combinations
from math import isqrt

N, D = map(int, input().split())
X = [list(map(int, input().split())) for _ in range(N)]
ans = 0
for p, q in combinations(X, 2):
    s = sum((a - b) ** 2 for a, b in zip(p, q))
    if isqrt(s) ** 2 == s:
        ans += 1
print(ans)
```

計算量：O(N² D)

## 間違えやすいところ

- 小数の平方根が整数かを `==` で調べるのは、誤差が心配です。

## 覚えておきたいこと

2 つ選ぶ組は `combinations(X, 2)`。
