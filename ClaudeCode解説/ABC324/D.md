# ABC324 D - Square Permutation

[問題ページ](https://atcoder.jp/contests/abc324/tasks/abc324_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平方数の方を全部調べる**

## 問題の要約

数字だけの長さ N の文字列 S を並べ替えてできる整数のうち、平方数はいくつありますか（先頭に 0 が来てもよい）。

- N ≤ 13

## 考え方

並べ替えを全部試すと `13!` = 62億通りになります。

平方数の方は、`10^13` より小さいものが約316万個しかありません。だから、**平方数を全部**調べて、「S と同じ数字を、同じ個数ずつ使っているか」を判定します。N 桁より短い数は、前に 0 を付けて考えます。

### 数字の個数を1つの整数にする

数字 d を1つ使うごとに `16^d` を足すと、個数の組を1つの整数で表せます（個数は13以下なので、混ざらない）。これがそろっていれば、同じ数字の並べ替えです。

numpy で、1桁ずつまとめて計算します。

## 小さい例で確認

入力
```text
4
4320
```

出力
```text
2
```

2304 = 48²、324 = 18²（0324）です。

## コード

```python
import math
import numpy as np

N = int(input())
S = input()
goal = sum(16 ** int(c) for c in S)
code = np.array([16**d for d in range(10)], dtype=np.int64)
x = np.arange(math.isqrt(10**N - 1) + 1, dtype=np.int64) ** 2
total = np.zeros(len(x), dtype=np.int64)
for _ in range(N):
    q = x // 10
    total += code[x - q * 10]
    x = q
print(int((total == goal).sum()))
```

計算量：O(10^(N/2) × N)

## 間違えやすいところ

- 0 も平方数です。S が全部 0 なら、答えは 1 です。

## 覚えておきたいこと

条件が2つあるときは、**数の少ない方（平方数）を全部調べて**、もう一方を判定する。
