# ABC162 C - Sum of gcd of Tuples (Easy)

[問題ページ](https://atcoder.jp/contests/abc162/tasks/abc162_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3重ループ**

## 問題の要約

1〜K の (a, b, c) の全部の組について、最大公約数の合計を求めてください。

- K ≤ 200

## 考え方

組は最大で `200³` = 800万通りです。

先に `g = gcd(a, b)` を計算しておくと、残りは `gcd(g, c)` だけです。

さらに、g が同じなら c についての合計も同じなので、g ごとに1回だけ計算しておくと、ずっと速くなります。

## 小さい例で確認

入力
```text
2
```

出力
```text
9
```

(2,2,2) だけが 2 で、残りの7組が 1 です。

## コード

```python
from math import gcd

K = int(input())
# total[g] = c を 1〜K で動かしたときの gcd(g, c) の合計
total = [0] + [sum(gcd(g, c) for c in range(1, K + 1)) for g in range(1, K + 1)]
print(sum(total[gcd(a, b)] for a in range(1, K + 1) for b in range(1, K + 1)))
```

計算量：O(K² log K)

## 間違えやすいところ

- 素直な3重ループは、CPython では時間がかかります。

## 覚えておきたいこと

3つの最大公約数は、**2つの結果と3つ目**で計算できる。
