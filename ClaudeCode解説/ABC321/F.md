# ABC321 F - #(subset sum = K) with Add and Erase

[問題ページ](https://atcoder.jp/contests/abc321/tasks/abc321_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：加えたボールの計算を、逆にたどって取り消す**

## 問題の要約

箱に整数 x のボールを入れたり、取り除いたりします。操作のたびに、「いくつかのボールを選んで合計を K にする方法の数」を答えてください（998244353 で割った余り）。

- Q, K ≤ 5000

## 考え方

`dp[s]` = 今あるボールから選んで、合計が s になる方法の数、とします。

### 入れるとき

```
新しい dp[s] = dp[s] + dp[s − x]
```

### 取り除くとき

ボールを入れた順番は結果に関係しないので、x のボールを「最後に入れた」と考えて、上の式を**逆に**使えます。

```
前の dp[s] = dp[s] − 前の dp[s − x]
```

小さい s から順に計算すれば、もどせます。

### numpy でまとめる

逆の計算は、1つ前の結果を使うので、そのままではまとめられません。式を続けて使うと、

```
前の dp[s] = dp[s] − dp[s−x] + dp[s−2x] − …
```

という、プラスとマイナスが交互に並ぶ合計になります。x 個ずつの行に並べた表にすれば、縦の累積和で計算できます。

## 小さい例で確認

入力
```text
5 5
+ 2
+ 3
- 2
+ 5
+ 2
```

出力
```text
0
1
0
1
2
```

最後は、{3, 5, 2} から 5 と 3 + 2 の2通りです。

## コード

```python
import sys
import numpy as np


def main():
    input = sys.stdin.readline
    Q, K = map(int, input().split())
    MOD = 998244353
    dp = np.zeros(K + 1, dtype=np.int64)
    dp[0] = 1
    out = []
    for _ in range(Q):
        op, x = input().split()
        x = int(x)
        if x <= K:
            if op == "+":
                new = dp.copy()
                new[x:] += dp[:-x]
                dp = new % MOD
            else:
                rows = K // x + 1
                table = np.zeros(rows * x, dtype=np.int64)
                table[:K + 1] = dp
                table = table.reshape(rows, x)
                table[1::2] *= -1
                table = np.cumsum(table, axis=0)
                table[1::2] *= -1
                dp = table.ravel()[:K + 1] % MOD
        out.append(int(dp[K]))
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q K)

## 間違えやすいところ

- 取り除くたびに最初から作り直すと、`Q² K` で間に合いません。

## 覚えておきたいこと

ナップサックの表は、**逆の計算で、1つの品物を取り消せる**。
