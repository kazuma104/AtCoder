# ABC313 F - Flip Machines

[問題ページ](https://atcoder.jp/contests/abc313/tasks/abc313_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：触れたいカードと、触れたくないカードに分ける**

## 問題の要約

N 枚のカード（表 A_i、裏 B_i）と、M 台のマシーン（カード X_j か Y_j のどちらかを半分の確率で裏返す）があります。使うマシーンを選んで、最後に見えている数の合計の期待値を最大にしてください。

- N ≤ 40、M ≤ 10^5

## 考え方

### 期待値の計算

X = Y のマシーンは、カードを必ず裏返せます。だから、そのカードは、大きい方を表にしておけます。

それ以外のマシーンを1台でも使ったカードは、表と裏が**半分ずつ**の確率になり、期待値は `(A + B) ÷ 2` です（2台以上使っても同じ）。

### カードを2種類に分ける

- **得なカード**（A < B）：触れると得をする
- **損なカード**（A ≥ B）：触れると損をする

マシーンは、つなぐカードの種類で分けられます。

- 得と得：必ず使う
- 損と損：使わない
- 得と損：損なカードに触れる代わりに、得なカードに触れられる

### 少ない方を全部試す

40枚なので、どちらかの種類は**20枚以下**です。

- 損なカードが20枚以下：触れる損なカードの集合を全部（`2^20` 通り）試す。そのどれかとつながっている得なカードは全部触れる
- 得なカードが20枚以下：`f[S]` = 「得なカードの集合 S の全部に触れるための、最小の損」を、損なカードを1枚ずつ見て更新する

```
f[S] = min( f[S], f[S から、そのカードがつながるものを除いた集合] + 損 )
```

どちらも numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3 1
3 10
10 6
5 2
1 2
```

出力
```text
19.500000
```

カード1で 3.5 の得、カード2で 2 の損です。18 + 1.5 です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + 2 * N:2]
    B = data[3:2 + 2 * N:2]
    pairs = {(x - 1, y - 1) for x, y in zip(data[2 + 2 * N::2], data[3 + 2 * N::2])}
    for x, y in pairs:
        if x == y and A[x] < B[x]:
            A[x], B[x] = B[x], A[x]
    gain = [b - a for a, b in zip(A, B)]  # 実際の 2 倍
    good = [i for i in range(N) if gain[i] > 0]
    bad = [i for i in range(N) if gain[i] <= 0]
    touched = set()
    near = {i: set() for i in range(N)}
    for x, y in pairs:
        near[x].add(y)
        near[y].add(x)
        if x != y and gain[x] > 0 and gain[y] > 0:
            touched |= {x, y}
    base = sum(gain[i] for i in touched)
    good = [i for i in good if i not in touched]
    if len(bad) <= len(good):
        S = np.arange(1 << len(bad))
        total = np.zeros(len(S), dtype=np.int64)
        for k, i in enumerate(bad):
            total += (S >> k & 1) * gain[i]
        for i in good:
            mask = sum(1 << k for k, j in enumerate(bad) if j in near[i])
            total += ((S & mask) != 0) * gain[i]
        best = int(total.max())
    else:
        S = np.arange(1 << len(good))
        cost = np.full(len(S), 10**9, dtype=np.int64)
        cost[0] = 0
        for i in bad:
            mask = sum(1 << k for k, j in enumerate(good) if j in near[i])
            cost = np.minimum(cost, cost[S & ~mask] - gain[i])
        total = -cost
        for k, i in enumerate(good):
            total += (S >> k & 1) * gain[i]
        best = int(total.max())
    print(sum(A) + (base + best) / 2)


main()
```

計算量：O(M + 2^(N/2) × N)

## 間違えやすいところ

- X = Y のマシーンがあるカードは、必ず大きい方を表にできます。その後で、種類を分けます。

## 覚えておきたいこと

40個を2種類に分けると、**少ない方は20個以下**。そちらを全部試す。
