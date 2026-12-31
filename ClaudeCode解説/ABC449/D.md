# ABC449 D - Make Target 2

[問題ページ](https://atcoder.jp/contests/abc449/tasks/abc449_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：x を決めて、y を内側と外側に分ける**

## 問題の要約

点 (x, y) は、`max(|x|, |y|)` が偶数なら黒です。`L ≤ x ≤ R`、`D ≤ y ≤ U` の中の、黒い点の個数を求めてください。

- 座標は −10^6 以上 10^6 以下

## 考え方

x を決めます（200 万通り）。`k = |x|` として、y を2つに分けます。

- **内側**（|y| ≤ k）：max は k なので、k が偶数なら全部黒
- **外側**（|y| > k）：max は |y| なので、y が偶数のものが黒

だから、

```
黒の個数 = （k が偶数なら、内側の個数） + （D〜U の偶数の個数） − （内側の偶数の個数）
```

内側は、y の範囲 `max(D, −k) 〜 min(U, k)` です。`a〜b` の偶数の個数は `⌊b ÷ 2⌋ − ⌊(a − 1) ÷ 2⌋` です。

numpy で、全部の x をまとめて計算します。

## 小さい例で確認

入力
```text
-1 2 0 2
```

出力
```text
7
```

x = −1, 0, 1 は y = 2 と、x = 0 の y = 0、x = 2 は全部 (3 個) です。

## コード

```python
import numpy as np

L, R, D, U = map(int, input().split())
k = np.abs(np.arange(L, R + 1))
a = np.maximum(D, -k)
b = np.maximum(np.minimum(U, k), a - 1)  # 範囲が空なら、個数を 0 にする


def even(a, b):  # a 以上 b 以下の偶数の個数
    return b // 2 - (a - 1) // 2


black = np.where(k % 2 == 0, b - a + 1, 0) + even(D, U) - even(a, b)
print(int(black.sum()))
```

計算量：O(R − L)

## 間違えやすいところ

- 内側の範囲が空になることがあります（D が k より大きいときなど）。

## 覚えておきたいこと

2次元の数え上げは、**片方を決めて、もう片方を O(1) で**数える。max は、どちらが大きいかで場合分け。
