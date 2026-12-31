# ABC274 F - Fishing

[問題ページ](https://atcoder.jp/contests/abc274/tasks/abc274_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番左の魚を決める**

## 問題の要約

N 匹の魚が数直線の上を、それぞれの速さで右へ泳いでいます。時刻 t と場所 x を1回だけ選び、その時に x 以上 x+A 以下にいる魚を全部捕まえます。重さの合計の最大値を求めてください。

- N ≤ 2000

## 考え方

捕まえる範囲の左端は、**どれかの魚にぴったり合わせて**よいです。そこで、左端に合わせる魚 i を全部試します。

魚 i から見ると、ほかの魚 j の場所は `d + v t`（d は最初の差、v は速さの差）です。これが 0 以上 A 以下になる時刻 t は、**1つの区間**です。

だから、「区間がたくさんあって、重さの合計が一番大きくなる時刻」を求める問題になります。区間の始まりの時刻だけを調べれば十分です。

時刻 t での合計 = (始まりが t 以下の区間の重さ) − (終わりが t より前の区間の重さ)

これを、並べ替えと累積和、二分探索で、numpy を使って計算します。N 匹について行うので、全体で `N² log N` です。

## 小さい例で確認

入力
```text
3 5
10 0 4
20 4 1
5 9 1
```

出力
```text
35
```

時刻 4/3 に、1匹目と2匹目が同じ場所にいて、3匹目がちょうど5だけ先にいます。

## コード

```python
import numpy as np

N, A = map(int, input().split())
data = np.array([list(map(int, input().split())) for _ in range(N)], dtype=np.int64)
W, X, V = data.T
best = 0
for i in range(N):
    d = X - X[i]
    v = V - V[i]
    base = int(W[(v == 0) & (d >= 0) & (d <= A)].sum())  # いつでも入っている魚
    moving = v != 0
    d, v, w = d[moving], v[moving], W[moving]
    t0 = -d / v  # 場所 0 を通る時刻
    t1 = (A - d) / v  # 場所 A を通る時刻
    start = np.maximum(np.minimum(t0, t1), 0)
    end = np.maximum(t0, t1)
    ok = end >= 0
    start, end, w = start[ok], end[ok], w[ok]
    if len(start) == 0:
        best = max(best, base)
        continue
    order = np.argsort(start)
    start, w_start = start[order], np.cumsum(w[order])
    order = np.argsort(end)
    end, w_end = end[order], np.concatenate([[0], np.cumsum(w[order])])
    # 同じ時刻の始まりは全部入れ、終わりがその時刻より前のものは引く
    inside = w_start[np.searchsorted(start, start, side="right") - 1]
    outside = w_end[np.searchsorted(end, start, side="left")]
    best = max(best, base + int((inside - outside).max()))
print(best)
```

計算量：O(N² log N)

## 間違えやすいところ

- 時刻は 0 以上です。過去の時刻は使えません。
- 端の時刻がぴったり重なる場合も、両方捕まえられます。

## 覚えておきたいこと

範囲を選ぶ問題は、**左端をどれか1つに合わせて**考える。
