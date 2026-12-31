# ABC442 G - Lightweight Knapsack

[問題ページ](https://atcoder.jp/contests/abc442/tasks/abc442_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重さの合計が 6 になるように、まとめて選ぶ**

## 問題の要約

重さが 1〜3 のアイテムが N 種類あり、i 種類目は価値 V_i、個数 K_i です。重さの合計が C 以下になるように選び、価値の合計を最大にしてください。

- N ≤ 2×10^5、C ≤ 2×10^9、K_i ≤ 10^9

## 考え方

C が大きいので、普通のナップサックはできません。重さが 3 種類しかないことを使います。

同じ重さの中では、価値の高い順に選びます。だから、「重さ 1 を a 個、2 を b 個、3 を c 個」の**個数**だけを決めればよいです。

### 6 でそろえる

重さが違うと、価値の高い順に選ぶだけではうまくいきません。そこで、どれも**重さ 6 のまとまり**にします。

- 重さ 1 は 6 個ずつ、重さ 2 は 3 個ずつ、重さ 3 は 2 個ずつ

`a mod 6`、`b mod 3`、`c mod 2` を先に決めます（`6 × 3 × 2 = 36` 通り）。その分（価値の高い方から）を先に取り、残りを順にまとまりにします。まとまりの重さは全部 6 なので、**3種類を混ぜて、価値の高い順**に、入るだけ取ればよいです。それぞれの種類の中では、まとまりの価値は、だんだん小さくなるので、順番も正しく守られます。

### 個数がとても多い

同じ価値のアイテムが何億個もあるので、まとまりも「価値 × 個数」の組で持ちます。まとまりが2つの種類にまたがる所は、種類の境目の分しかないので、組の数は 2N 個くらいです。

## 小さい例で確認

入力
```text
3 7
1 5 2
2 9 3
3 14 1
```

出力
```text
33
```

重さ 2 を 2 個（18）と、重さ 3 を 1 個（14）で 32 です。重さ 1 を 2 個、2 を 1 個、3 を 1 個なら 33 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
C = int(data[1])
W, V, K = data[2::3], data[3::3], data[4::3]


def prepare(w):  # groups[r] = (先に r 個取ったときの価値, まとまりの価値, まとまりの個数)
    order = np.flatnonzero(W == w)
    order = order[np.argsort(-V[order], kind="stable")]
    v = V[order]
    k = np.minimum(K[order], C)
    count = np.concatenate(([0], np.cumsum(k)))  # 個数の累積和
    value = np.concatenate(([0], np.cumsum(k * v)))  # 価値の累積和
    v = np.concatenate((v, [0]))
    total = int(count[-1])

    def best(n):  # 価値の高い順に n 個取ったときの価値
        i = np.searchsorted(count, n, "right") - 1
        return value[i] + (n - count[i]) * v[i]

    g = 6 // w
    result = []
    for r in range(g):
        if r > total:
            result.append(None)
            continue
        # 1 つの種類の中にできるまとまり
        first = np.maximum(0, -((r - count[:-1]) // g))
        last = (count[1:] - r) // g
        inside = np.maximum(0, last - first)
        # 種類の境目をまたぐまとまり
        q = (count[1:-1] - r) // g
        q = np.unique(q[((count[1:-1] - r) % g != 0) & (count[1:-1] > r)])
        q = q[r + (q + 1) * g <= total]
        cross = best(r + (q + 1) * g) - best(r + q * g)
        gv = np.concatenate((v[:-1] * g, cross))
        gn = np.concatenate((inside, np.ones(len(q), dtype=np.int64)))
        keep = gn > 0
        gv, gn = gv[keep], gn[keep]
        s = np.argsort(-gv, kind="stable")
        result.append((int(best(np.int64(r))), gv[s], gn[s]))
    return result


G = [prepare(1), prepare(2), prepare(3)]
ans = 0
for r1, g1 in enumerate(G[0]):
    for r2, g2 in enumerate(G[1]):
        for r3, g3 in enumerate(G[2]):
            rest = C - r1 - 2 * r2 - 3 * r3
            if rest < 0 or g1 is None or g2 is None or g3 is None:
                continue
            n = rest // 6  # 取れるまとまりの個数
            gv = np.concatenate((g1[1], g2[1], g3[1]))
            gn = np.concatenate((g1[2], g2[2], g3[2]))
            s = np.argsort(-gv, kind="stable")
            gv, gn = gv[s], gn[s]
            count = np.cumsum(gn)
            i = int(np.searchsorted(count, n))
            total = g1[0] + g2[0] + g3[0] + int((gv[:i] * gn[:i]).sum())
            if i < len(gv):
                before = int(count[i - 1]) if i > 0 else 0
                total += (n - before) * int(gv[i])
            ans = max(ans, total)
print(ans)
```

計算量：O(36 N log N)

## 間違えやすいところ

- 「価値 ÷ 重さ」の高い順に取るだけでは、すき間ができて最大にならないことがあります。

## 覚えておきたいこと

重さの種類が少ないナップサックは、**最小公倍数の重さにまとめ**、余りの分だけ全部試す。
