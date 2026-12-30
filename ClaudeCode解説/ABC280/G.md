# ABC280 G - Do Use Hexagon Grid 2

[問題ページ](https://atcoder.jp/contests/abc280/tasks/abc280_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの向きの、一番小さい点を決める**

## 問題の要約

六角形のマスの上に N 個の点があります。どの2点の距離も D 以下になるように、1個以上の点を選ぶ方法は何通りですか（998244353 で割った余り）。

- N ≤ 300

## 考え方

### 距離の式

このマスでは、2点の差が (x, y) のとき、距離は `max(|x|, |y|, |x − y|)` です。

だから、`z = x − y` とすると、条件は「選んだ点の x の幅、y の幅、z の幅が、どれも D 以下」になります。

### 一番小さい点で分ける

選んだ点の集合ごとに、「x が一番小さい点 i」「y が一番小さい点 j」「z が一番小さい点 k」が決まります（同じ値のときは、並べ替えた順番で前のものとする）。

(i, j, k) を決めると、残りの点は、「3つの向きのどれでも、その点以後で、差が D 以下」の範囲から自由に選べます。範囲にある点の個数を c とすると、i, j, k は必ず選ぶので、

```
2^(c − (i, j, k の中の違う点の個数)) 通り
```

です（i, j, k も範囲に入っていなければ 0 通り）。

### 速く数える

(i, j) を決めたとき、x と y の条件に合う点に印を付け、z の順に並べて累積和をとれば、どの k についても c がすぐに分かります。全部で `N³` = 2700万回で、numpy なら速いです。

## 小さい例で確認

入力
```text
3 1
0 0
1 1
2 2
```

出力
```text
5
```

1個が3通り、隣同士の2個が2通りです。

## コード

```python
import numpy as np

N, D = map(int, input().split())
MOD = 998244353
points = np.array([list(map(int, input().split())) for _ in range(N)], dtype=np.int64)
X, Y = points.T
Z = X - Y


def window(values):  # w[i][p]: i を一番小さい点としたとき、点 p が範囲に入るか
    place = np.empty(N, dtype=np.int64)
    place[np.argsort(values, kind="stable")] = np.arange(N)
    return (place[None, :] >= place[:, None]) & (values[None, :] - values[:, None] <= D)


order = np.argsort(Z, kind="stable")
X, Y, Z = X[order], Y[order], Z[order]  # 点を z の順に並べる
in_x, in_y = window(X), window(Y)
end = np.searchsorted(Z, Z + D, side="right")  # k の範囲は [k, end[k])

power = np.ones(N + 1, dtype=np.int64)
for i in range(1, N + 1):
    power[i] = power[i - 1] * 2 % MOD
index = np.arange(N)
ans = 0
for i in range(N):
    both = in_x[i] & in_y  # both[j][p]
    total = np.zeros((N, N + 1), dtype=np.int64)
    total[:, 1:] = np.cumsum(both, axis=1)
    count = total[:, end] - total[:, :-1]  # count[j][k]
    ok = both & both[:, i][:, None] & both[index, index][:, None]  # i, j, k が x, y の範囲に入る
    ok &= (index <= i) & (i < end)  # i が z の範囲に入る
    ok &= (index[None, :] <= index[:, None]) & (index[:, None] < end[None, :])  # j も
    j, k = np.nonzero(ok)
    different = 1 + (j != i) + ((k != i) & (k != j))
    ans += int(power[count[j, k] - different].sum())
print(ans % MOD)
```

計算量：O(N³)

## 間違えやすいところ

- 同じ座標の値があると、一番小さい点が2つになって、2回数えてしまいます。並べ替えた順番で1つに決めます。

## 覚えておきたいこと

「幅が D 以下の集合」は、**一番小さいものを決めて**数えると、重ならない。
