# ABC109 C - Skip

[問題ページ](https://atcoder.jp/contests/abc109/tasks/abc109_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最大公約数**

## 問題の要約

座標 X から出発し、`+D` か `−D` の移動だけで、N 個の都市を全部訪れます。D の最大値を求めてください。

## 考え方

X から都市 x へ行けるのは、差 `|x − X|` が D の倍数のときです。

全部の都市で成り立つ最大の D は、全部の差の**最大公約数**です。

## 小さい例で確認

入力
```text
3 3
1 7 11
```

出力
```text
2
```

差は 2, 4, 8 で、最大公約数は 2 です。

## コード

```python
from math import gcd

N, X = map(int, input().split())
D = 0
for x in map(int, input().split()):
    D = gcd(D, abs(x - X))
print(D)
```

計算量：O(N log(最大))

## 間違えやすいところ

- `gcd(0, a) = a` なので、最初の値を 0 にしておけば、特別な処理はいりません。

## 覚えておきたいこと

「全部が D の倍数」の最大の D は**最大公約数**。
