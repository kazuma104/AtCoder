# ABC440 C - Striped Horse

[問題ページ](https://atcoder.jp/contests/abc440/tasks/abc440_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：余りごとに合計し、輪の上を動く窓**

## 問題の要約

N 個のマスを塗るコスト C_i があります。x を選ぶと、`(i + x) mod 2W < W` となるマスを全部塗ります。コストの合計の最小を求めてください（テストケースは T 個。N の合計、W の合計は 2×10^5 以下）。

## 考え方

塗るかどうかは、`i mod 2W` だけで決まります。だから、余りごとにコストを合計しておきます。余りは 2W 個です。

x を変えると、塗られる余りは、輪に並んだ 2W 個の中の、**続いた W 個**になります。x を動かすと、この窓が1つずつずれます。

窓の合計は、2周分の累積和から、引き算1回で求まります。全部の窓を試して、最小を選びます。

## 小さい例で確認

入力
```text
1
5 2
4 1 3 2 5
```

出力
```text
4
```

余り 0〜3 の合計は 2, 9, 1, 3 です。続いた 2 つの最小は、1 + 3 = 4 です。

## コード

```python
import sys
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, W = data[p], data[p + 1]
        s = [0] * (2 * W)
        for i in range(N):
            s[i % (2 * W)] += data[p + 2 + i]
        p += 2 + N
        total = [0] + list(accumulate(s + s))
        print(min([total[k + W] - total[k] for k in range(2 * W)]))


main()
```

計算量：O(N + W)

## 間違えやすいところ

- 窓が輪の最後をまたぐ場合もあります。

## 覚えておきたいこと

周期のある条件は、**余りごとにまとめる**。輪の窓は、2周分の累積和。
