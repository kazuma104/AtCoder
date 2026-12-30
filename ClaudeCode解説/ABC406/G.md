# ABC406 G - Travelling Salesman Problem

[問題ページ](https://atcoder.jp/contests/abc406/tasks/abc406_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：折れ線の傾きの変わり目を持つ（slope trick）**

## 問題の要約

数直線の 0 にいるあなたが、商人 1, 2, …, N から順に品物を受け取ります。自分が1動くとコスト C、商人が1動くとコスト D です。最小のコストと、受け取る場所の列 A を1つ求めてください。

- N ≤ 2×10^5、C, D ≤ 10^5

## 考え方

受け取る場所を `A_1, …, A_N`（A_0 = 0）とすると、コストは

```
Σ ( C × |A_i − A_{i−1}| + D × |A_i − X_i| )
```

です。

### 折れ線の関数

`f_i(x)` = 商人 i から場所 x で受け取るまでの、最小のコスト。これは、下にふくらんだ**折れ線**になります。式は、

1. `g(x) = min_y ( f_{i−1}(y) + C |x − y| )`：f の傾きを、−C 以上 C 以下に切りそろえる。傾きが −C より急な所と、C より急な所を、なだらかにするだけ
2. `f_i(x) = g(x) + D |x − X_i|`：場所 X_i で、傾きが 2D 増える

そこで、関数そのものではなく、「どこで傾きがどれだけ増えるか」（**変わり目**）の集まりを持ちます。

- g の変わり目の量は、いつも合計 2C
- 2 で、場所 X_i に 2D を加える
- 次の 1 で、左はしから D、右はしから D を取り除く

左はしと右はしから取るので、小さい順と大きい順の、2つの**優先度付きキュー**を使います。同じ変わり目を両方に入れ、残りの量を共通の配列で持ちます。

### 場所を復元する

1 で切りそろえた場所を `[l, r]` とすると、次の場所 x に対して、一番よい y は、**x を [l, r] の中に収めたもの**です（中なら動かなくてよい）。

最後の `f_N` の最小の場所（左から量 C + D の所）を A_N とし、後ろから順に求めます。

## 小さい例で確認

入力
```text
3 1 2
1 3 -1
```

出力
```text
（省略）
```

D の方が大きいので、自分が 0 → 1 → 3 → −1 と動いて、コスト 7 です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, C, D = data[:3]
    X = data[3:]
    place = [0]  # 変わり目の場所
    rest = [2 * C]  # 変わり目の、残りの量
    small, large = [(0, 0)], [(0, 0)]
    low, high = [], []

    def cut(heap, amount):  # はしから amount だけ取り除き、最後の場所を返す
        while True:
            i = heap[0][1]
            if rest[i] == 0:
                heappop(heap)
            elif rest[i] >= amount:
                rest[i] -= amount
                return place[i]
            else:
                amount -= rest[i]
                rest[i] = 0
                heappop(heap)

    for x in X:
        i = len(place)
        place.append(x)
        rest.append(2 * D)
        heappush(small, (x, i))
        heappush(large, (-x, i))
        low.append(cut(small, D))
        high.append(cut(large, D))
    # 最後の関数の最小：左から C + D の所（D は、もう取り除いてある）
    a = cut(small, C)
    A = [0] * N
    for i in range(N - 1, -1, -1):
        if i < N - 1:
            a = min(max(a, low[i]), high[i])
        A[i] = a
    cost = 0
    now = 0
    for a, x in zip(A, X):
        cost += C * abs(a - now) + D * abs(a - x)
        now = a
    print(cost)
    print(*A)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 場所ごとの表を作る DP だと、`N × 2×10^5` 回になります。

## 覚えておきたいこと

`|x − a|` の足し算と、「傾きを切りそろえる」だけの DP は、**傾きの変わり目を優先度付きキューで持つ**（slope trick）。
