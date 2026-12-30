# ABC254 D - Together Square

[問題ページ](https://atcoder.jp/contests/abc254/tasks/abc254_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平方数を取り除いた残りが同じ**

## 問題の要約

N 以下の正の整数の組 (i, j) で、i × j が平方数になるものは何個ですか。

- N ≤ 2×10^5

## 考え方

i から、割り切れる一番大きい**平方数**を取り除いた残りを `f(i)` とします。例えば 12 = 4 × 3 なので f(12) = 3 です。

i × j が平方数 ⇔ `f(i) = f(j)`

（残りの素因数は全部1個ずつなので、掛けて2個ずつになるには、全く同じでなければなりません。）

だから、f の値ごとに個数 c を数え、`c × c` を足します。

一番大きい平方数の約数は、k = 1, 2, 3, … の順に、`k²` の倍数に印を付け直していけば求まります。

## 小さい例で確認

入力
```text
4
```

出力
```text
6
```

(1,1), (1,4), (4,1), (4,4), (2,2), (3,3) です。

## コード

```python
from collections import Counter

N = int(input())
square = [1] * (N + 1)  # 割り切れる一番大きい平方数
k = 2
while k * k <= N:
    for m in range(k * k, N + 1, k * k):
        square[m] = k * k
    k += 1
count = Counter(i // square[i] for i in range(1, N + 1))
print(sum(c * c for c in count.values()))
```

計算量：O(N)

## 間違えやすいところ

- (i, j) と (j, i) は別に数えます。

## 覚えておきたいこと

積が平方数 ⇔ **平方数を除いた残りが同じ**。
