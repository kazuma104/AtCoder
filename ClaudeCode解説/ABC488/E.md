# ABC488 E - High Average Segments

[問題ページ](https://atcoder.jp/contests/abc488/tasks/abc488_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：答えを決めて引き算し、転倒数を数える**

## 問題の要約

数列 A の、全部の続いた部分の平均のうち、小さい方から K 番目の値の、整数部分を求めてください。

- N ≤ 10^5

## 考え方

### 二分探索

「平均が X より小さい部分が、K 個以上あるか」が分かれば、答えは二分探索できます。答えの整数部分が v なら、「v + 1 より小さい部分は K 個以上、v より小さい部分は K 個未満」です。

### 平均を合計に直す

平均が X より小さいのは、`A_i − X` の合計がマイナスのときです。`A_i − X` の累積和を P とすると、

```
P_j < P_i （i < j）
```

の組の個数、つまり**転倒数**です。

### 転倒数を numpy で

P を順位に直すと、0〜N の並べ替えになります。順位を2進数で見て、上のビットから順に、

- 上のビットが同じグループの中で、「1 が前、0 が後ろ」の組の個数を、累積和で数える
- グループの中を、「0 を前、1 を後ろ」に、順番を変えずに分ける

とすると、17 回で全部の転倒数が分かります（ウェーブレット行列と同じ考え方）。二分探索は 30 回なので、間に合います。

## 小さい例で確認

入力
```text
3 4
1 2 4
```

出力
```text
2
```

平均は 1, 1.5, 2, 2.33…, 3, 4 です。

## コード

```python
import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N, K = int(data[0]), int(data[1])
    S = np.concatenate(([0], np.cumsum(data[2:])))
    M = N + 1
    place = np.arange(M)
    B = N.bit_length()

    def inversions(P):
        rank = np.empty(M, dtype=np.int64)
        rank[np.argsort(P, kind="stable")] = place
        total = 0
        ones = np.zeros(M + 1, dtype=np.int64)
        for b in range(B - 1, -1, -1):
            bit = rank >> b & 1
            np.cumsum(bit, out=ones[1:])
            start = place >> (b + 1) << (b + 1)  # グループの始まり
            before = ones[:-1] - ones[start]  # グループの中で、前にある 1 の個数
            total += int((before * (1 - bit)).sum())
            to = np.where(bit, start + (1 << b) + before, place - before)
            new = np.empty(M, dtype=np.int64)
            new[to] = rank
            rank = new
        return total

    low, high = 0, 10**9  # 平均が low + 1 より小さい部分は、K 個未満（low = 0 も同じ）
    while high - low > 1:
        mid = (low + high) // 2
        if inversions(S - place * (mid + 1)) >= K:
            high = mid
        else:
            low = mid
    print(high)


main()
```

計算量：O(N log N × log(A の最大))

## 間違えやすいところ

- 平均を小数で計算すると、ちょうど整数のときに間違えることがあります。

## 覚えておきたいこと

平均の問題は、**X を引いて合計の正負**にする。K 番目は二分探索。
