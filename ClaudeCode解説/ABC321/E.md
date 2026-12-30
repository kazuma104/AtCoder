# ABC321 E - Complete Binary Tree

[問題ページ](https://atcoder.jp/contests/abc321/tasks/abc321_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上に登ってから、もう一方の子へ下りる**

## 問題の要約

頂点 i の親が `i ÷ 2`（切り捨て）である、N 頂点の完全二分木があります。頂点 X からの距離がちょうど K の頂点の個数を求めてください（T 個の質問）。

- T ≤ 10^5、N ≤ 10^18

## 考え方

### ある頂点から、下へちょうど k 進んだ頂点

頂点 v から下へ k 進んだ頂点の番号は、`v × 2^k` から `v × 2^k + 2^k − 1` までの連続した範囲です。N をこえるものを除けば、個数はすぐに分かります。

### 距離 K の頂点

- X から下へ K 進んだもの
- X から上へ i 回登った頂点 p（i = 1, 2, …）から、
  - i = K なら、p 自身
  - i < K なら、来た方とは**違う側の子**へ1つ下り、そこから下へ `K − i − 1` 進んだもの

を全部足します。登る回数は60回以下です。

違う側の子の番号は、来た頂点の番号の一番下のビットを逆にしたもの（`x ^ 1`）です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
10 2 0
10 2 1
10 2 2
10 2 3
10 2 4
```

出力
```text
1
3
4
2
0
```

頂点2から距離2なのは、8, 9, 10, 3 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for q in range(1, len(data), 3):
        N, x, K = data[q], data[q + 1], data[q + 2]

        def below(v, k):  # v から下へちょうど k 進んだ頂点の個数
            if k > 60:
                return 0
            left = v << k
            if left > N:
                return 0
            return min(N, left + (1 << k) - 1) - left + 1

        ans = below(x, K)
        while x > 1 and K > 0:
            K -= 1  # 1 つ登る
            if K == 0:
                ans += 1
            else:
                ans += below(x ^ 1, K - 1)
            x >>= 1
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O(T log N)

## 間違えやすいところ

- K はとても大きいことがあるので、2^K をそのまま計算すると大変です。

## 覚えておきたいこと

木の距離は、「**上に i 回登って、反対側へ下りる**」に分けて数える。
