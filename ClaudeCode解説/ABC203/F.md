# ABC203 F - Weed

[問題ページ](https://atcoder.jp/contests/abc203/tasks/abc203_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：操作回数は少ない**

## 問題の要約

N 本の草があります。青木が最大 K 本抜いた後、高橋が「一番高い草の半分より高い草を全部抜く」を繰り返します。高橋の操作回数を最小にし、その中で青木の抜く本数を最小にしてください。

- N ≤ 2×10^5

## 考え方

### 操作回数は最大31回

1回の操作で、一番高い草の高さは半分以下になります。高さは 10^9 以下なので、約30回で全部なくなります。

### DP

低い順に並べ、`f[c][i]` = 「低い方から i 本を、高橋が c 回以下で抜き終わるために、青木が抜く最小の本数」とします。i 番目（その中で一番高い草）について、

- 青木が抜く → `f[c][i−1] + 1`
- 高橋が抜く → 1回の操作で、高さが半分より高い草が全部なくなる。残りは「高さが半分以下」の本数 low[i] → `f[c−1][low[i]]`

c = 0 では、全部を青木が抜くので `f[0][i] = i` です。`f[c][N] ≤ K` になる最小の c が答えです。

`f[c][i] − i` は「左から見た最小値」の形になるので、numpy の `minimum.accumulate` でまとめて計算できます。

## 小さい例で確認

入力
```text
3 1
1 2 9
```

出力
```text
2 1
```

青木が 9 を抜くと、高橋は 2、1 の順に2回かかります。何も抜かなければ3回です。

## コード

```python
import numpy as np

N, K = map(int, input().split())
A = np.sort(np.array(input().split(), dtype=np.int64))
index = np.arange(N + 1)
low = np.zeros(N + 1, dtype=np.int64)
low[1:] = np.searchsorted(A, A // 2, side="right")  # 半分以下の本数

f = index.copy()  # 0 回のときは、全部を青木が抜く
count = 0
while f[N] > K:
    g = f[low]
    g[0] = 0
    f = index + np.minimum.accumulate(g - index)
    count += 1
print(count, int(f[N]))
```

計算量：O(N log(最大の高さ))

## 間違えやすいところ

- 青木が高い草から順に抜くのが最善とは限りません。

## 覚えておきたいこと

半分になる操作は**回数が少ない**ので、回数を DP の状態にできる。
