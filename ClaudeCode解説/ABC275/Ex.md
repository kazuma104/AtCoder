# ABC275 Ex - Monster

[問題ページ](https://atcoder.jp/contests/abc275/tasks/abc275_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：折れ線の傾きをヒープで持つ**

## 問題の要約

N 匹のモンスターが並び、体力 A_i、バリア B_i があります。範囲 [l, r] を選び、`max(B_l〜B_r)` の魔力で、範囲の全員の体力を1減らせます。全員を 0 以下にする最小の魔力を求めてください。

- N ≤ 10^5

## 考え方

### 一番高いバリアで分ける

範囲の中で一番高いバリア B_m を含む攻撃は、どうせ B_m の魔力が必要なので、**範囲全体**を攻撃するのが得です。残りは、m の左と右に分かれます。これは**デカルト木**（一番大きいものを根にして、左右に分ける木）の形です。

`f(x)` = 「上から（もっと高いバリアの攻撃で）すでに x 回攻撃されているとき、この範囲を全部倒すのに必要な、追加の魔力」とします。

```
f(x) = min_{y ≥ x, y ≥ A_m} ( B_m × (y − x) + f左(y) + f右(y) )
```

### 折れ線で考える

f は、右に行くほど下がって 0 になる、下にふくらんだ**折れ線**です。「どこで傾きがどれだけ変わるか」だけを、ヒープに入れて持ちます。上の式は、

1. 左と右の折れ線を足す → ヒープを合わせる
2. y ≥ A_m の条件 → A_m より左の折れ目を捨てる
3. y を大きくできる → 傾きの急さは B_m まで。急すぎる分は、左の折れ目から削る。足りない分は、A_m に折れ目を足す

という操作になります。操作の後、一番左の傾きの急さは、いつもちょうど B_m です。

答えは f(0) で、`Σ (折れ目の場所 × 傾きの変化)` です。

ヒープを合わせるときは、**小さい方を大きい方に入れる**（マージテク）ので、全体で O(N log² N) です。

## 小さい例で確認

入力
```text
3
3 1 2
2 5 1
```

出力
```text
10
```

全体を1回（5）、1番目を2回（4）、3番目を1回（1）です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:1 + N]
    B = data[1 + N:]
    # デカルト木（一番大きい B が根）
    left = [-1] * N
    right = [-1] * N
    stack = []
    for i in range(N):
        last = -1
        while stack and B[stack[-1]] < B[i]:
            last = stack.pop()
        left[i] = last
        if stack:
            right[stack[-1]] = i
        stack.append(i)
    root = stack[0]
    order = [root]
    for v in order:
        if left[v] >= 0:
            order.append(left[v])
        if right[v] >= 0:
            order.append(right[v])

    heaps = [None] * N  # (折れ目の場所, 傾きの変化)
    for v in reversed(order):  # 子から先に
        total = 0  # 傾きの変化の合計 = 一番左の傾きの急さ
        heap = []
        for c in (left[v], right[v]):
            if c >= 0:
                total += B[c]
                other = heaps[c]
                heaps[c] = None
                if len(heap) < len(other):
                    heap, other = other, heap
                for item in other:
                    heappush(heap, item)
        while heap and heap[0][0] < A[v]:  # A より左の折れ目を捨てる
            total -= heappop(heap)[1]
        while total > B[v]:  # 急すぎる分を、左から削る
            x, d = heappop(heap)
            if total - d < B[v]:
                heappush(heap, (x, d - (total - B[v])))
                total = B[v]
            else:
                total -= d
        if total < B[v]:
            heappush(heap, (A[v], B[v] - total))
        heaps[v] = heap
    print(sum(x * d for x, d in heaps[root]))


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- 同じ高さのバリアがあっても、どちらを根にしても正しい答えになります。

## 覚えておきたいこと

「1つの数 x の関数」が折れ線になる DP は、**折れ目だけをヒープで持つ**（スロープトリック）。
