# ABC439 D - Kadomatsu Subsequence

[問題ページ](https://atcoder.jp/contests/abc439/tasks/abc439_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中の番号を決めて、左右の個数を掛ける**

## 問題の要約

数列 A から、番号の組 (i, j, k) を選びます。`A_i : A_j : A_k = 7 : 5 : 3` で、j が3つの中で一番小さいか一番大きいものの個数を求めてください。

- N ≤ 3×10^5

## 考え方

**j を決めます**。`A_j = 5t` のとき、`A_i = 7t`、`A_k = 3t` でなければなりません（A_j が 5 の倍数でなければ 0 個）。

- j が一番大きい：j より左にある `7t` の個数 × `3t` の個数
- j が一番小さい：j より右にある `7t` の個数 × `3t` の個数

左にある個数は、左から見ながら辞書で数えます。右にある個数は、（全体の個数） − （左にある個数）です。`7t`、`5t`、`3t` は違う数なので、j 自身が混ざることはありません。

## 小さい例で確認

入力
```text
6
7 3 5 3 7 7
```

出力
```text
3
```

j = 3 で、左は 1 × 1、右は 2 × 1 です。

## コード

```python
from collections import Counter

N = int(input())
A = list(map(int, input().split()))
total = Counter(A)
left = Counter()
ans = 0
for a in A:
    if a % 5 == 0:
        x, y = a // 5 * 7, a // 5 * 3
        p, q = left[x], left[y]
        ans += p * q + (total[x] - p) * (total[y] - q)
    left[a] += 1
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- i と k の順番はどちらでもよいです。

## 覚えておきたいこと

3つ組は、**特別な役の1つ（ここでは j）を決めて**、残り2つの個数を掛ける。
