# ABC434 D - Clouds

[問題ページ](https://atcoder.jp/contests/abc434/tasks/abc434_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ちょうど1つの雲だけのマスを数える**

## 問題の要約

2000×2000 のマス目に、N 個の長方形の雲があります。雲 k だけを取り除いたとき、どの雲にも覆われていないマスの個数を、全部の k について求めてください。

- N ≤ 2×10^5

## 考え方

マスごとに、覆っている雲の数を数えます（**2次元のいもす法**）。

雲 k を取り除いたとき、雲のないマスは、

- 最初から雲がないマス
- **雲 k だけ**に覆われていたマス = 「覆っている雲がちょうど 1 つのマス」のうち、雲 k の長方形の中にあるもの

です。「ちょうど 1 つのマス」を 1、ほかを 0 とした表の**2次元の累積和**を作っておけば、長方形の中の個数は O(1) で求まります。

## 小さい例で確認

入力
```text
3
1 2 1 2
2 3 2 3
5 5 5 5
```

出力
```text
3999995
3999995
3999993
```

雲のないマスは 4000000 − 8 です。雲 1 だけのマスが 3、雲 2 だけが 3、雲 3 だけが 1 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
U, D, L, R = data[1:].reshape(-1, 4).T
X = 2002
change = (
    np.bincount(U * X + L, minlength=X * X)
    + np.bincount((D + 1) * X + R + 1, minlength=X * X)
    - np.bincount((D + 1) * X + L, minlength=X * X)
    - np.bincount(U * X + R + 1, minlength=X * X)
).reshape(X, X)
cover = change.cumsum(axis=0).cumsum(axis=1)  # マスを覆う雲の数
zero = int((cover[1:2001, 1:2001] == 0).sum())
one = (cover == 1).astype(np.int64).cumsum(axis=0).cumsum(axis=1)
ans = zero + one[D, R] - one[U - 1, R] - one[D, L - 1] + one[U - 1, L - 1]
print("\n".join(map(str, ans.tolist())))
```

計算量：O(N + 2000²)

## 間違えやすいところ

- 2つ以上の雲に覆われたマスは、1つ取り除いても、まだ覆われています。

## 覚えておきたいこと

「1つだけ取り除いたとき」は、**ちょうど1つに覆われている所**を数える。
