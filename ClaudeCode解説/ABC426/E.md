# ABC426 E - Closest Moment

[問題ページ](https://atcoder.jp/contests/abc426/tasks/abc426_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：相手から見た動きは、点と線分の距離**

## 問題の要約

2人が、それぞれのスタートからゴールへ、速さ 1 でまっすぐ歩き、着いたら止まります。2人の距離の最小を求めてください（テストケースは T 個）。

- T ≤ 2×10^5

## 考え方

先に着く方の時刻を t1 とし、動きを2つに分けます。

1. 時刻 0〜t1：2人とも動く
2. 時刻 t1 から後の人が着くまで：1人だけ動く

どちらの間も、**片方から見たもう片方の位置**は、まっすぐに、同じ速さで動きます。だから、その間の距離の最小は、「**原点と線分の距離**」です。

線分 P〜Q と原点の距離は、

- 一番近い点の場所 `s = −P・(Q − P) ÷ |Q − P|²` を求め、0〜1 に切りそろえる
- `P + s (Q − P)` の長さ

（・は内積）。テストケースが多いので、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2
0 0 3 0
4 0 1 0
0 0 1 0
0 3 5 3
```

出力
```text
0
3
```

1つ目は、2人が真ん中で出会います。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.float64)
q = data[1:].reshape(-1, 8).T
ts, tg, as_, ag = q[0:2], q[2:4], q[4:6], q[6:8]
lt = np.hypot(*(tg - ts))  # 歩く長さ（かかる時間）
la = np.hypot(*(ag - as_))
t1 = np.minimum(lt, la)
t2 = np.maximum(lt, la)


def place(start, goal, length, t):  # 時刻 t の場所
    return start + (goal - start) * np.minimum(t / length, 1.0)


def difference(t):
    return place(as_, ag, la, t) - place(ts, tg, lt, t)


def distance(P, Q):  # 原点と、線分 PQ の距離
    d = Q - P
    square = (d * d).sum(axis=0)
    s = np.where(square > 1e-18, -(P * d).sum(axis=0) / np.maximum(square, 1e-18), 0.0)
    s = np.clip(s, 0.0, 1.0)
    return np.hypot(*(P + s * d))


p0, p1, p2 = difference(np.zeros_like(t1)), difference(t1), difference(t2)
ans = np.minimum(distance(p0, p1), distance(p1, p2))
print("\n".join(["%.10f" % x for x in ans.tolist()]))
```

計算量：O(T)

## 間違えやすいところ

- 2人が同じ向きに歩くと、相手から見て動かないので、0 で割らないようにします。

## 覚えておきたいこと

2つの物の最短の距離は、**相手から見た動き（線分）と原点の距離**。
