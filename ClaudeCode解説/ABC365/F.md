# ABC365 F - Takahashi on Grid

[問題ページ](https://atcoder.jp/contests/abc365/tasks/abc365_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「通れる範囲にしぼって、ずらす」計算を2倍ずつ合成**

## 問題の要約

x = 1〜N の縦の列に、通れる範囲 [L_x, U_x] があります。隣の列の範囲とは重なっています。2点の間の最短の移動回数を、Q 回答えてください。

- N, Q ≤ 2×10^5

## 考え方

### 進み方

横には `|tx − sx|` 進むだけで、もどる必要はありません。縦は、**次の列に入れないときだけ、入れる所まで動く**のが最善です。つまり、列 x に入るとき、y を [L_x, U_x] の中の一番近い値に直します。最後に、ty まで動きます。

### まとめて進む計算

いくつかの列を続けて通る計算は、いつも次の形になります。

1. y を、ある範囲 [a, b] の一番近い値 y' に直す（費用は `|y − y'|`）
2. 決まった量 s だけずれた場所に出る。費用が k 増える

（途中で必ず1点を通ることになると、a = b になり、その後の動きは全員同じになります。それまでは s = k = 0 です。）

### 合成

前半 (a, b, s, k) と後半 (c, d, t, m) の合成は、

- 新しい範囲：`lo = c を [a, b] に直した値`、`hi = d を [a, b] に直した値`
- lo から入ったとすると、前半を出る場所は `q = lo + s`。それを [c, d] に直したものを q' とする
- 新しいずれ：`q' + t − lo`、新しい費用：`k + |q − q'| + m`

です。

「1列、2列、4列、8列、…をまとめた計算」を先に作っておけば（**ダブリング**）、1つの質問は 18 回以下で答えられます。全部の質問をいっしょに、numpy で計算します。

## 小さい例で確認

入力
```text
4
1 5
3 3
1 3
1 4
2
1 4 3 1
1 1 4 4
```

出力
```text
5
6
```

1つ目は、列2の y = 3 を必ず通ります。

## コード

```python
import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    a = data[1:1 + 2 * N:2].copy()
    b = data[2:2 + 2 * N:2].copy()
    s = np.zeros(N, dtype=np.int64)
    k = np.zeros(N, dtype=np.int64)
    sx, sy, tx, ty = data[2 + 2 * N:].reshape(-1, 4).T
    # 左から右へ進むようにそろえる
    swap = sx > tx
    sx, tx = np.where(swap, tx, sx), np.where(swap, sx, tx)
    sy, ty = np.where(swap, ty, sy), np.where(swap, sy, ty)
    rest = tx - sx  # あと通る列の数
    ans = rest.copy()
    x = sx.copy()  # 次に入る列（0 から数えて）
    y = sy.copy()
    step = 1
    while True:
        go = np.flatnonzero(rest & step)
        if len(go):
            v = x[go]
            old = y[go]
            new = np.clip(old, a[v], b[v])
            ans[go] += np.abs(old - new) + k[v]
            y[go] = new + s[v]
            x[go] += step
        step *= 2
        if step > N:
            break
        # 2 倍の長さの計算を作る
        half = step // 2
        n = len(a) - half
        c, d, t, m = a[half:], b[half:], s[half:], k[half:]
        a, b, s, k = a[:n], b[:n], s[:n], k[:n]
        low = np.clip(c, a, b)
        high = np.clip(d, a, b)
        q = low + s
        r = np.clip(q, c, d)
        a, b, s, k = low, high, r + t - low, k + np.abs(q - r) + m
    ans += np.abs(y - ty)
    print("\n".join(map(str, ans.tolist())))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 右から左へ行く質問は、始まりと終わりを入れかえます。

## 覚えておきたいこと

同じ形の計算が続くときは、**合成しても同じ形**になる表し方を見つけて、ダブリングする。
