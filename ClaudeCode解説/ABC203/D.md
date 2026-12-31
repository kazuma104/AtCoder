# ABC203 D - Pond

[問題ページ](https://atcoder.jp/contests/abc203/tasks/abc203_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：中央値は二分探索で「より大きい数」を数える**

## 問題の要約

N×N のマス目に高さが書かれています。K×K の区画のうち、中央値（大きい方から `K²÷2+1` 番目）が一番低いものの、中央値を求めてください。

- N ≤ 800

## 考え方

区画ごとに並べ替えると遅いので、「**中央値を x 以下にできる区画があるか**」を考えて二分探索します。

大きい方から t+1 番目（t = K² ÷ 2 の切り捨て）の数が x 以下 ⇔ x より大きい数が **t 個以下**

だから、「x より大きいマスを 1、それ以外を 0」とした表を作り、K×K の区画の合計が t 以下のものがあるかを調べます。区画の合計は、**2次元の累積和**ですぐ計算できます。

二分探索は約30回、1回は64万マスなので、numpy で速く計算できます。

## 小さい例で確認

入力
```text
2 1
1 7
5 3
```

出力
```text
1
```

1×1 の区画なので、最小の1です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
A = data[2:].reshape(N, N)
limit = K * K // 2

ng, ok = -1, int(A.max())
while ok - ng > 1:
    x = (ok + ng) // 2
    total = np.zeros((N + 1, N + 1), dtype=np.int64)
    total[1:, 1:] = (A > x).cumsum(axis=0).cumsum(axis=1)
    count = total[K:, K:] - total[:-K, K:] - total[K:, :-K] + total[:-K, :-K]
    if count.min() <= limit:
        ok = x
    else:
        ng = x
print(ok)
```

計算量：O(N² log(最大値))

## 間違えやすいところ

- 答えが 0 のこともあるので、だめな方は −1 から始めます。

## 覚えておきたいこと

中央値の問題は、**「x より大きいか」の 0 と 1**に変えて二分探索。
