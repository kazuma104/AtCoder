# ABC163 E - Active Infants

[問題ページ](https://atcoder.jp/contests/abc163/tasks/abc163_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい順に端へ置くDP**

## 問題の要約

N 人の幼児を並べ替えます。活発度 A の幼児が x から y に移ると、`A × |x − y|` のうれしさになります。合計の最大値を求めてください。

- N ≤ 2000

## 考え方

活発度の**大きい子から順に、空いている左端か右端**に置くのが最善です。大きい子ほど、遠くへ動かしたいからです。

`dp[l]` を「今までに左に l 人置いたときの最大の合計」とします。i 人置いたなら、右に置いたのは `i − l` 人です。次の子（元の位置 x）は、

- 左に置く：位置 l → `A × |x − l|`
- 右に置く：位置 `N − 1 − (i − l)` → `A × |x − その位置|`

numpy で、全部の l をまとめて計算します。

## 小さい例で確認

入力
```text
3
1 5 2
```

出力
```text
10
```

並びを 2, 1, 5 にすると、5×1 + 2×2 + 1×1 = 10 です。

## コード

```python
import numpy as np

N = int(input())
A = list(map(int, input().split()))
children = sorted(((a, x) for x, a in enumerate(A)), reverse=True)

dp = np.zeros(1, dtype=np.int64)
for i, (a, x) in enumerate(children):
    left = np.arange(i + 1)  # 左に置いた人数
    new = np.zeros(i + 2, dtype=np.int64)
    new[1:] = dp + a * np.abs(x - left)  # 左に置く
    right_place = N - 1 - (i - left)
    new[:-1] = np.maximum(new[:-1], dp + a * np.abs(x - right_place))  # 右に置く
    dp = new
print(int(dp.max()))
```

計算量：O(N²)

## 間違えやすいところ

- 「遠い方の端に置く」という単純な方法では、後の子の場所がなくなって損をすることがあります。

## 覚えておきたいこと

両端から埋めるときは、**左に置いた数**だけを状態にする。
