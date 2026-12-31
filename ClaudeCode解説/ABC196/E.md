# ABC196 E - Filters

[問題ページ](https://atcoder.jp/contests/abc196/tasks/abc196_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：関数をまとめる**

## 問題の要約

「a を足す」「a との大きい方」「a との小さい方」という N 個の関数を順に使います。Q 個の x について、結果を求めてください。

- N, Q ≤ 2×10^5

## 考え方

x ごとに N 個の関数を使うと、400億回になります。そこで、**関数を1つにまとめます**。

この3種類の関数を何回重ねても、必ず次の形になります。

```
f(x) = min(上限, max(下限, x + 足す数))
```

「足す数」「下限」「上限」の3つだけを更新していきます。

- a を足す → 3つとも a を足す
- a との大きい方 → 下限と上限を、それぞれ a との大きい方にする
- a との小さい方 → 下限と上限を、それぞれ a との小さい方にする

## 小さい例で確認

入力
```text
3
-10 2
10 1
10 3
5
-15 -10 -5 0 5
```

出力
```text
0
0
5
10
10
```

f(x) = min(10, max(0, x + 10)) になります。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
add = 0
low = -10**18
high = 10**18
for _ in range(N):
    a, t = map(int, input().split())
    if t == 1:
        add += a
        low += a
        high += a
    elif t == 2:
        low = max(low, a)
        high = max(high, a)
    else:
        low = min(low, a)
        high = min(high, a)
input()
for x in map(int, input().split()):
    print(min(high, max(low, x + add)))
```

計算量：O(N + Q)

## 間違えやすいところ

- 「大きい方」にするとき、上限も更新しないと、下限が上限を超えてしまいます。

## 覚えておきたいこと

同じ操作を大勢に行うときは、**操作の方を1つにまとめる**。
