# ABC252 Ex - K-th beautiful Necklace

[問題ページ](https://atcoder.jp/contests/abc252/tasks/abc252_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：半分に分けて、上のビットから決める**

## 問題の要約

N 個の宝石（色 D_i、美しさ V_i）から、C 色を1個ずつ選びます。美しさは XOR です。全部の選び方の中で、K 番目に大きい美しさを求めてください。

- N ≤ 70、V_i < 2^60

## 考え方

### 半分に分ける

選び方の数は、色ごとの個数の積です。N が 70 のとき、最大は3個ずつの約 `3^23` = 約1000億通りになります。

そこで、色を2つのグループに分けて、それぞれの選び方の XOR を全部求めます。積がだいたい同じになるように分ければ、どちらも数十万個くらいで済みます（**半分全列挙**）。

### 上のビットから決める

2つのリスト X, Y から1つずつ選んだ XOR の、K 番目に大きい値を求めます。答えの上のビットから順に、「ここまでが決まった値で、次のビットが 1 になる組の数」を数えます。

- その数が K 以上 → 答えのこのビットは 1
- 少ない → K からその数を引き、このビットは 0

Y を並べておくと、「上のビットが決まった値の Y」は続いた範囲になります。x ごとにこの範囲を持っておき、ビットごとに、二分探索で範囲を2つに分けます。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
4 2 2
1 1
1 2
2 4
2 1
```

出力
```text
5
```

XOR は 5, 0, 6, 3 なので、2番目に大きいのは 5 です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, C, K = data[:3]
    groups = [[] for _ in range(C + 1)]
    for i in range(N):
        groups[data[3 + 2 * i]].append(data[4 + 2 * i])

    # 個数の積が同じくらいになるように、2 つに分ける
    X = np.zeros(1, dtype=np.int64)
    Y = np.zeros(1, dtype=np.int64)
    for g in sorted(groups[1:], key=len, reverse=True):
        g = np.array(g, dtype=np.int64)
        if len(X) <= len(Y):
            X = (X[:, None] ^ g).ravel()
        else:
            Y = (Y[:, None] ^ g).ravel()
    if len(X) > len(Y):
        X, Y = Y, X
    X.sort()
    Y.sort()

    low = np.zeros(len(X), dtype=np.int64)  # x ごとの、Y の範囲
    high = np.full(len(X), len(Y), dtype=np.int64)
    ans = 0
    for b in range(59, -1, -1):
        # 範囲の中で、ビット b が 1 になる最初の場所
        prefix = ((X ^ ans) >> (b + 1)) << 1 | 1
        middle = np.searchsorted(Y, prefix << b)
        y_one = high - middle  # Y のビットが 1 の個数
        x_bit = (X >> b & 1).astype(bool)
        # XOR のビットを 1 にするには、x と y のビットが違えばよい
        count = int(np.where(x_bit, middle - low, y_one).sum())
        if count >= K:
            ans |= 1 << b
            choose_one = ~x_bit
        else:
            K -= count
            choose_one = x_bit
        low = np.where(choose_one, middle, low)
        high = np.where(choose_one, high, middle)
        alive = low < high  # 相手がいなくなった x は捨てる
        X, low, high = X[alive], low[alive], high[alive]
    print(ans)


main()
```

計算量：O(60 × 3^(N/6) log)

## 間違えやすいところ

- 色の番号の順に半分に分けると、片方の選び方がとても多くなることがあります。

## 覚えておきたいこと

選び方が多すぎるときは**半分全列挙**。XOR の K 番目は**上のビットから**個数を数えて決める。
