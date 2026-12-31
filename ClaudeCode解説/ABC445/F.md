# ABC445 F - Exactly K Steps 2

[問題ページ](https://atcoder.jp/contests/abc445/tasks/abc445_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：min と + の行列のべき乗**

## 問題の要約

N 頂点の全部の組 (i, j) に、コスト C_{i,j} の矢印があります。頂点 s から始めて、ちょうど K 回動いて s にもどるコストの最小を、全部の s について求めてください。

- N ≤ 100、K ≤ 10^9

## 考え方

`D_k[i][j]` = i から j へ、ちょうど k 回で行くコストの最小、とします。途中の頂点 m で分ければ、

```
D_{a+b}[i][j] = min_m ( D_a[i][m] + D_b[m][j] )
```

これは、行列の掛け算の「掛ける」を「足す」に、「足す」を「最小」に変えたものです。普通の行列と同じように、順番をまとめてもよい（結合法則が成り立つ）ので、**2乗をくり返す方法**で、K 乗を log K 回の掛け算で求められます。

掛け算1回は `100³` = 100 万回なので、numpy を使えば、60 回でも一瞬です。

答えは `D_K` の対角線です。

## 小さい例で確認

入力
```text
2 3
5 1
2 9
```

出力
```text
8
8
```

1 → 1 → 2 → 1 で 5 + 1 + 2 = 8 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
C = data[2:].reshape(N, N)


def times(X, Y):
    return (X[:, :, None] + Y[None, :, :]).min(axis=1)


ans = None
while K > 0:
    if K & 1:
        ans = C if ans is None else times(ans, C)
    C = times(C, C)
    K >>= 1
print("\n".join(map(str, np.diag(ans).tolist())))
```

計算量：O(N³ log K)

## 間違えやすいところ

- 「K 回以内」ではなく「ちょうど K 回」です。

## 覚えておきたいこと

「ちょうど K 回の移動の最小」は、**min と + の行列の、2乗のくり返し**。
