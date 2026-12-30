# ABC338 C - Leftover Recipes

[問題ページ](https://atcoder.jp/contests/abc338/tasks/abc338_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：料理 A の人数を全部試す**

## 問題の要約

N 種類の材料が Q_i グラムずつあります。料理 A は1人分に A_i グラム、料理 B は B_i グラム使います。合わせて最大で何人分作れますか。

- N ≤ 10、Q_i ≤ 10^6

## 考え方

料理 A の人数 a は、多くても 10^6 です（A_i ≥ 1 の材料があるため）。だから、**a を全部試せます**。

a を決めると、材料 i の残りは `Q_i − a × A_i` です。料理 B の人数は、材料ごとの `（残り） ÷ B_i` の最小です。

10^6 × 10 回の計算なので、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2
800 300
100 100
200 10
```

出力
```text
5
```

A を 2 人分、B を 3 人分です。

## コード

```python
import numpy as np

N = int(input())
Q = list(map(int, input().split()))
A = list(map(int, input().split()))
B = list(map(int, input().split()))
most = min(q // a for q, a in zip(Q, A) if a > 0)
x = np.arange(most + 1)  # 料理 A の人数
y = np.full(most + 1, 10**9)  # 料理 B の人数
for q, a, b in zip(Q, A, B):
    if b > 0:
        y = np.minimum(y, (q - a * x) // b)
print((x + y).max())
```

計算量：O(N × Q の最大)

## 間違えやすいところ

- A_i や B_i が 0 の材料で割らないようにします。

## 覚えておきたいこと

2種類の個数を決める問題は、**片方を全部試して、もう片方を計算**で求める。
