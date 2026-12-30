# ABC294 F - Sugar Water 2

[問題ページ](https://atcoder.jp/contests/abc294/tasks/abc294_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：濃度を決めて、組を数える**

## 問題の要約

高橋さんは N 本、青木さんは M 本の砂糖水（砂糖と水の量）を持っています。1本ずつ選んで混ぜる NM 通りのうち、濃度が高い方から K 番目の濃度を求めてください。

- N, M ≤ 5×10^4

## 考え方

答えの濃度を p（0〜1）と決めて、「濃度が p 以上になる組が K 個以上あるか」を調べ、**二分探索**します。

### 組を数える

砂糖 a と c、水 b と d を混ぜて、濃度が p 以上になる条件は、

```
a + c ≥ p (a + b + c + d)
```

です。高橋さんと青木さんの分に分けると、

```
( a − p(a + b) ) + ( c − p(c + d) ) ≥ 0
```

となります。つまり、それぞれの砂糖水に「点数」を付けて、**2つの点数の和が 0 以上**になる組を数えればよいです。

青木さんの点数を並べ替えておき、高橋さんのそれぞれの点数について、二分探索で個数を数えます。numpy でまとめて計算できます。

濃度の二分探索を50回ほど行えば、十分に正確です。

## 小さい例で確認

入力
```text
1 2 1
1 1
1 0
0 1
```

出力
```text
66.666666666666657
```

1 + 1 = 2 と水 1 で、約 66.7% です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, K = data[:3].tolist()
A, B = data[3:3 + 2 * N].reshape(-1, 2).T
C, D = data[3 + 2 * N:].reshape(-1, 2).T


def count(p):  # 濃度が p 以上の組の個数
    x = np.sort(A - p * (A + B))
    y = np.sort(C - p * (C + D))
    return int((M - np.searchsorted(y, -x)).sum())


low, high = 0.0, 1.0
for _ in range(50):
    mid = (low + high) / 2
    if count(mid) >= K:
        low = mid
    else:
        high = mid
print(f"{low * 100:.15f}")
```

計算量：O((N + M) log(N + M) × 50)

## 間違えやすいところ

- 答えは割合ではなくパーセントなので、最後に100を掛けます。

## 覚えておきたいこと

「割合が p 以上」は、**p を掛けて移項し、1つずつの点数の和**に直す。
