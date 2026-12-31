# ABC442 F - Diagonal Separation 2

[問題ページ](https://atcoder.jp/contests/abc442/tasks/abc442_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：境目が、下の行ほど左にある**

## 問題の要約

N×N の白黒のマス目を塗り替えて、「どの行も、左が白、右が黒」「どの列も、上が白、下が黒」の形にします。塗り替えるマスの最小の個数を求めてください。

- N ≤ 5000

## 考え方

i 行目の白の個数を k_i とします。行の条件は、「左から k_i 個が白で、残りが黒」です。

列の条件（白の下に黒、黒の下は黒）は、「上の行で黒なら、下の行でも黒」、つまり **k_1 ≥ k_2 ≥ … ≥ k_N** ということです。

上の行から順に、`dp[k]` = 「今の行の白が k 個のときの、塗り替えた個数の最小」を求めます。

```
dp[k] = min_{j ≥ k}（前の行の dp[j]） + （今の行を「白 k 個」にするコスト）
```

- `min_{j ≥ k}` は、右からの**累積の最小**
- コストは、「左 k 個の中の黒」 + 「残りの中の白」で、累積和で求まる

1 行につき O(N) なので、全部で 2500 万回です。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3
..#
#..
.##
```

出力
```text
2
```

2 行目の左と右を塗り替えて、.## にします。… 白は 2, 1, 1 個です。

## コード

```python
import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N = int(data[0])
    dp = np.zeros(N + 1, dtype=np.int64)
    for row in data[1:]:
        black = (np.frombuffer(row, dtype=np.uint8) == 35).astype(np.int64)
        left = np.concatenate(([0], np.cumsum(black)))  # 左 k 個の中の黒
        total = int(left[N])
        white = (N - np.arange(N + 1)) - (total - left)  # 残りの中の白
        dp = np.minimum.accumulate(dp[::-1])[::-1] + left + white
    print(int(dp.min()))


main()
```

計算量：O(N²)

## 間違えやすいところ

- 白の個数は、下へ行くほど減るか同じです。逆にしないように気をつけます。

## 覚えておきたいこと

行と列の「左が白、上が白」は、**行ごとの境目が一方向に動く**こと。1行ずつの DP + 累積の最小。
