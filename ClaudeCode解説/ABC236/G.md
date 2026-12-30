# ABC236 G - Good Vertices

[問題ページ](https://atcoder.jp/contests/abc236/tasks/abc236_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：min と max の行列の累乗**

## 問題の要約

時刻 t に、頂点 u_t から v_t への辺が加わります。頂点 1 からちょうど L 回動いて着ける頂点を「良い頂点」とします。それぞれの頂点が初めて良い頂点になる時刻を求めてください。

- N ≤ 100、L ≤ 10^9

## 考え方

### 道の「できる時刻」

L 本の辺の道は、使う辺が**全部**加わったときに通れます。だから、道ができる時刻は、辺の時刻の**最大値**です。

頂点 i が良い頂点になる時刻は、L 本の辺の道の中で、この最大値が**一番小さいもの**です。

### 行列の累乗

`D[i][j]` = i から j へ、ちょうど n 本の辺で行く道の「時刻の最大値」の最小、とします。n 本と m 本をつなぐと、

```
D_{n+m}[i][j] = min over k ( max(D_n[i][k], D_m[k][j]) )
```

これは、行列の掛け算の「足し算を min、掛け算を max」に変えたものです。普通の掛け算と同じように、2乗を繰り返して L 乗を計算できます。

numpy を使えば、100×100×100 の計算が30〜60回で済みます。

## 小さい例で確認

入力
```text
2 2 2
1 2
2 1
```

出力
```text
2 -1
```

1 → 2 → 1 は、時刻2にできます。

## コード

```python
import numpy as np

N, T, L = map(int, input().split())
INF = 10**9
D = np.full((N, N), INF)
for t in range(1, T + 1):
    u, v = map(int, input().split())
    D[u - 1, v - 1] = t


def multiply(A, B):
    # A の行ごとに計算する
    return np.array([np.maximum(row[:, None], B).min(axis=0) for row in A])


now = np.full((1, N), INF)  # 頂点 1 から 0 本の辺で行く
now[0, 0] = 0
while L > 0:
    if L & 1:
        now = multiply(now, D)
    D = multiply(D, D)
    L >>= 1
print(*[x if x < INF else -1 for x in now[0].tolist()])
```

計算量：O(N³ log L)

## 間違えやすいところ

- 「L 回以内」ではなく「ちょうど L 回」です。

## 覚えておきたいこと

「ちょうど L 本の道」は**行列の累乗**。足し算と掛け算を min と max に変えても使える。
