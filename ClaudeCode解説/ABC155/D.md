# ABC155 D - Pairs

[問題ページ](https://atcoder.jp/contests/abc155/tasks/abc155_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：K 番目を二分探索**

## 問題の要約

N 個の整数から2つを選んだ積を、小さい順に並べたとき、K 番目の値を求めてください。

- N ≤ 2×10^5、マイナスの数もある

## 考え方

### 値を決めて個数を数える

「積が T 以下の組が何個あるか」を数えられれば、それが K 個以上になる**一番小さい T** が答えです。T を二分探索します。

### T 以下の組の数え方

A を小さい順に並べ、片方の数 a を決めます。

- `a > 0`：相手は `T ÷ a`（切り捨て）以下の数
- `a < 0`：相手は `T ÷ a`（切り上げ）以上の数
- `a = 0`：積は 0 なので、T ≥ 0 なら全部

どれも、並べ替えた A の中の境目を探せば数えられます。numpy の `searchsorted` で、全部の a についてまとめて計算します。

自分自身との組（`a × a ≤ T`）を引き、同じ組を2回数えているので2で割ります。

## 小さい例で確認

入力
```text
4 3
3 3 -4 -2
```

出力
```text
-6
```

積は −12, −12, −6, −6, 8, 9。3番目は −6 です。

## コード

```python
import numpy as np

N, K = map(int, input().split())
A = np.sort(np.array(input().split(), dtype=np.int64))
minus = A[A < 0]
plus = A[A > 0]
zeros = N - len(minus) - len(plus)
squares = A * A


def count(T):
    # 積が T 以下の組の数
    c = int(np.searchsorted(A, T // plus, side="right").sum())
    c += N * len(minus) - int(np.searchsorted(A, -(T // -minus)).sum())
    if T >= 0:
        c += N * zeros
    c -= int((squares <= T).sum())  # 自分自身との組
    return c // 2


ng, ok = -10**18 - 1, 10**18
while ok - ng > 1:
    middle = (ok + ng) // 2
    if count(middle) >= K:
        ok = middle
    else:
        ng = middle
print(ok)
```

計算量：O(N log N × log(値の範囲))

## 間違えやすいところ

- マイナスの数で割ると、大小の向きが逆になります。

## 覚えておきたいこと

「K 番目に小さい値」は、**「T 以下が K 個以上か」の二分探索**。
