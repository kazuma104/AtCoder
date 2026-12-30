# ABC258 E - Packing Potatoes

[問題ページ](https://atcoder.jp/contests/abc258/tasks/abc258_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次の箱の始まりをたどって、周期を見つける**

## 問題の要約

重さ W_0〜W_{N−1} のじゃがいもが繰り返し流れてきます。箱に順に入れ、合計が X 以上になったら次の箱にします。K 番目の箱のじゃがいもの個数を答えてください（質問は Q 個）。

- N, Q ≤ 2×10^5、K ≤ 10^12

## 考え方

### 始まる場所ごとの個数

箱が場所 i（N で割った余り）から始まるとき、何個入るかを `count[i]` とします。

1周の合計を T とすると、`X ÷ T` 周分は必ず入ります。残りの `X を T で割った余り` の分は、**しゃくとり法**で求まります（始まりを進めると、終わりも進む）。

### 周期

次の箱の始まりは `(i + count[i]) を N で割った余り` です。始まりは N 種類しかないので、たどっていくと必ず同じ場所にもどり、**輪**に入ります。

最初にもどった場所を見つけておけば、K 番目の箱の始まりは、割り算ですぐに分かります。

## 小さい例で確認

入力
```text
3 3 5
3 4 1
1
2
100
```

出力
```text
2
3
3
```

[3,4], [1,3,4], [1,3,4], … となります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q, X = data[:3]
    W = data[3:3 + N]
    T = sum(W)
    laps, rest = divmod(X, T)
    count = [0] * N
    r = 0  # 場所 i から r-1 までを入れている
    weight = 0
    for i in range(N):
        while weight < rest:
            weight += W[r % N]
            r += 1
        count[i] = laps * N + (r - i)
        if r > i:
            weight -= W[i]
        else:
            r = i + 1  # rest が 0 のときは、何も入れない

    order = []  # 箱の始まりの場所を、順番に並べたもの
    when = [-1] * N
    v = 0
    while when[v] < 0:
        when[v] = len(order)
        order.append(v)
        v = (v + count[v]) % N
    start = when[v]  # ここから輪が始まる
    length = len(order) - start

    out = []
    for k in data[3 + N:]:
        k -= 1
        if k >= len(order):
            k = start + (k - start) % length
        out.append(count[order[k]])
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- X が1周の合計より大きいと、1箱に N 個より多く入ることがあります。

## 覚えておきたいこと

「次の始まり」が決まっているなら、**たどって周期**を見つける。
