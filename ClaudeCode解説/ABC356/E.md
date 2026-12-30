# ABC356 E - Max/Min

[問題ページ](https://atcoder.jp/contests/abc356/tasks/abc356_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：商が k 以上になるものを、倍数ごとに数える**

## 問題の要約

数列 A の全部の組 (i < j) について、`（大きい方） ÷ （小さい方）` の切り捨ての合計を求めてください。

- N ≤ 2×10^5、A_i ≤ 10^6

## 考え方

小さい方を a と決めます。大きい方が b のとき、`b ÷ a` の切り捨ては、「`b ≥ a, b ≥ 2a, b ≥ 3a, …` のうち、成り立つものの個数」です。

だから、`more[x]` = 「x 以上の要素の個数」を先に作っておくと、a に対する合計は、

```
more[a] + more[2a] + more[3a] + …
```

です。足す回数は `10^6 ÷ a` で、a の種類ごとに1回だけ計算すれば、全部で `10^6 × log` 回くらい（**調和級数**）です。

### 同じ値

a が c 個あるとき、上の合計には、a 自身（c 個、商は 1）も入っています。だから、a より大きい相手だけの合計は `（上の合計） − c` で、これを c 倍します。a 同士の組は、商が 1 なので `c (c − 1) / 2` を足します。

## 小さい例で確認

入力
```text
3
2 3 4
```

出力
```text
4
```

1 + 2 + 1 です。

## コード

```python
import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)
TOP = 10**6
count = np.bincount(A, minlength=TOP + 1)
more = np.cumsum(count[::-1])[::-1]  # x 以上の個数
ans = 0
for a in np.flatnonzero(count).tolist():
    c = int(count[a])
    ans += c * (int(more[a::a].sum()) - c) + c * (c - 1) // 2
print(ans)
```

計算量：O(A の最大 × log)

## 間違えやすいところ

- 同じ値の要素ごとに計算すると、全部が 1 のときに間に合わなくなります。種類ごとに1回だけ計算します。

## 覚えておきたいこと

`b ÷ a` の切り捨ては、**「b ≥ ka となる k の個数」**と見て、倍数ごとに足す。
