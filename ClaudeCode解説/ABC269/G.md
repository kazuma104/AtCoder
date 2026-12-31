# ABC269 G - Reversible Cards 2

[問題ページ](https://atcoder.jp/contests/abc269/tasks/abc269_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：差の種類は少ない**

## 問題の要約

N 枚のカードの表に A_i、裏に B_i が書かれています。A と B の全部の合計は M です。k = 0〜M について、見えている数の合計を k にするために裏返す最小の枚数を求めてください（無理なら −1）。

- N, M ≤ 2×10^5

## 考え方

全部表のときの合計は `ΣA` です。カード i を裏返すと、合計が `d_i = B_i − A_i` だけ変わります。だから、「d_i をいくつか選んで足す」ナップサック問題です。

### 差の種類は少ない

`Σ|d_i| ≤ M` なので、違う d の種類は多くありません。1, 2, 3, … と違う数を足すとすぐに M を超えるので、種類は √M に比例する数（1000 くらい）です。

### 同じ差のカードをまとめる

d が c 枚あるとき、`1, 2, 4, 8, …, 残り` 枚の束に分けます。束を選ぶ・選ばないで、0〜c 枚の全部の枚数が作れます。だから、c 枚が log c 個くらいの束で済みます。

束ごとに、`dp[k] = min(dp[k], dp[k − 束の差] + 束の枚数)` を計算します。numpy で配列をまとめてずらせば、1回は一瞬です。

d = 0 のカードは、裏返す意味がありません。

## 小さい例で確認

入力
```text
2 8
1 3
3 1
```

出力
```text
-1
-1
1
-1
0
-1
1
-1
-1
```

最初は 4 です。1枚裏返すと 6 か 2 になります。

## コード

```python
import sys
from collections import Counter
import numpy as np

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
A, B = data[2::2], data[3::2]
INF = 10**9
dp = np.full(M + 1, INF, dtype=np.int64)
dp[sum(A)] = 0
for d, c in Counter(b - a for a, b in zip(A, B)).items():
    if d == 0:
        continue
    k = 1
    while c > 0:
        k = min(k, c)  # k 枚の束
        shift = d * k
        new = dp.copy()
        if shift > 0:
            new[shift:] = np.minimum(new[shift:], dp[:-shift] + k)
        else:
            new[:shift] = np.minimum(new[:shift], dp[-shift:] + k)
        dp = new
        c -= k
        k *= 2
dp[dp >= INF] = -1
print("\n".join(map(str, dp.tolist())))
```

計算量：O(M√M × log)

## 間違えやすいところ

- 差はマイナスのこともあるので、配列をずらす向きに気をつけます。

## 覚えておきたいこと

**合計が M 以下なら、違う値の種類は √M くらい**しかない。同じ値は2倍ずつの束にまとめる。
