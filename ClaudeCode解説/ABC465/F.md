# ABC465 F - Sjeltzer?

[問題ページ](https://atcoder.jp/contests/abc465/tasks/abc465_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：6次元の累積和**

## 問題の要約

6 桁の ID とサイズを持つドリンクが N 個あります。クエリ (x, y) ごとに、どの桁 k でも `x_k ≤ s_k ≤ y_k` となる ID の、サイズの合計を答えてください。

- N, Q ≤ 3×10^5

## 考え方

ID を、6 個の数字を座標とする **6次元**の点と考えます。クエリは、6次元の直方体の中の合計です。

2次元の累積和と同じように、6次元の**累積和**を作ります。桁ごとに、その向きへ累積していけばよいです。

クエリでは、桁ごとに「y_k まで」か「x_k の1つ手前まで」かを選ぶ、`2^6 = 64` 通りを、足したり引いたりします（手前を選んだ個数が奇数なら引く）。

どこかの桁で `x_k > y_k` なら、当てはまる ID はないので、答えは 0 です（式のままでは正しくならない）。

numpy で、全部のクエリをまとめて計算します。

## 小さい例で確認

入力
```text
3
000123 5
000999 7
120000 9
3
000000 000999
000100 120123
000002 000001
```

出力
```text
12
5
0
```

2つ目は、桁ごとに見るので、120000 は 4 桁目が 1 以上でなく、当てはまりません。

## コード

```python
import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N = int(data[0])
    S = np.array(data[1:1 + 2 * N:2], dtype=np.int64)
    V = np.array(data[2:2 + 2 * N:2], dtype=np.int64)
    Q = int(data[1 + 2 * N])
    X = np.array(data[2 + 2 * N::2], dtype=np.int64)
    Y = np.array(data[3 + 2 * N::2], dtype=np.int64)

    def digits(A):  # 上の桁から順に
        return [A // 10**k % 10 for k in range(5, -1, -1)]

    # 累積和。先頭に 0 を 1 つ付けて、11^6 の大きさにする
    total = np.zeros((11,) * 6, dtype=np.int64)
    total[tuple(d + 1 for d in digits(S))] = V
    for axis in range(6):
        total = np.cumsum(total, axis=axis)
    total = total.ravel()
    x, y = digits(X), digits(Y)
    ans = np.zeros(Q, dtype=np.int64)
    for mask in range(64):
        place = np.zeros(Q, dtype=np.int64)
        sign = 1
        for k in range(6):
            if mask >> k & 1:
                place = place * 11 + x[k]
                sign = -sign
            else:
                place = place * 11 + y[k] + 1
        ans += sign * total[place]
    for k in range(6):
        ans[x[k] > y[k]] = 0
    print("\n".join(map(str, ans.tolist())))


main()
```

計算量：O(6 × 11^6 + 64 Q)

## 間違えやすいところ

- 6 桁の整数の大小で考えてはいけません。桁ごとの条件です。

## 覚えておきたいこと

桁ごとの範囲の合計は、**桁数の次元の累積和**。1つのクエリは 2^次元 回の足し引き。
