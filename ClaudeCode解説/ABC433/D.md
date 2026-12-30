# ABC433 D - 183183

[問題ページ](https://atcoder.jp/contests/abc433/tasks/abc433_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つなげる右側の桁数ごとに、余りを数える**

## 問題の要約

正の整数 x, y の 10 進法の表記をつなげた数を f(x, y) とします。f(A_i, A_j) が M の倍数になる組 (i, j) の個数を求めてください（i = j でもよい）。

- N ≤ 2×10^5、M ≤ 10^9、A_i ≤ 10^9

## 考え方

A_j の桁数を d とすると、

```
f(A_i, A_j) = A_i × 10^d + A_j
```

これが M の倍数になるのは、`A_j mod M` が `−A_i × 10^d mod M` と同じときです。

桁数 d は 1〜10 の 10 通りだけです。d ごとに、

1. 桁数が d の A_j の、M で割った余りを並べておく
2. 全部の i について、欲しい余りがいくつあるかを、**二分探索**で数える

numpy の `searchsorted` で、まとめて数えます。

## 小さい例で確認

入力
```text
4 7
4 2 21 5
```

出力
```text
2
```

4 と 2 をつなげた 42、21 と 21 をつなげた 2121 = 7 × 303 です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
ans = 0
for d in range(1, 11):
    B = np.sort(A[(A >= 10 ** (d - 1)) & (A < 10**d)] % M)
    if len(B) == 0:
        continue
    want = np.sort(-(A % M * (10**d % M)) % M)
    ans += int((np.searchsorted(B, want, "right") - np.searchsorted(B, want, "left")).sum())
print(ans)
```

計算量：O(10 N log N)

## 間違えやすいところ

- 全部の組を調べると 400 億組になります。

## 覚えておきたいこと

つなげた数は **「左 × 10^桁数 + 右」**。右の桁数で分ければ、余りを数えるだけになる。
