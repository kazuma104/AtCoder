# ABC153 E - Crested Ibis vs Monster

[問題ページ](https://atcoder.jp/contests/abc153/tasks/abc153_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数制限のないナップサック**

## 問題の要約

体力 H のモンスターを倒します。魔法 i は体力を A_i 減らし、魔力を B_i 使います。同じ魔法は何度でも使えます。魔力の合計の最小値を求めてください。

- H ≤ 10^4、N ≤ 10^3

## 考え方

`dp[h]` を「体力 h のモンスターを倒す最小の魔力」とします。最初にどの魔法を使うかを全部試して、

```
dp[h] = 全部の魔法についての最小（ dp[h − A_i] + B_i ）
```

h − A_i がマイナスなら、もう倒しているので dp[0] = 0 を使います。

計算は `10^4 × 10^3` = 1000万回なので、numpy を使って、全部の魔法をまとめて計算します。

## 小さい例で確認

入力
```text
9 3
8 3
4 2
2 1
```

出力
```text
4
```

8 と 2 の魔法で 3 + 1 = 4 です。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

H, N = map(int, input().split())
spells = np.array([input().split() for _ in range(N)], dtype=np.int64)
A = spells[:, 0]
B = spells[:, 1]

dp = np.zeros(H + 1, dtype=np.int64)
for h in range(1, H + 1):
    dp[h] = (dp[np.maximum(h - A, 0)] + B).min()
print(int(dp[H]))
```

計算量：O(HN)

## 間違えやすいところ

- 「魔力1あたりの効果」が高い順に使っても、最小とは限りません。

## 覚えておきたいこと

何度でも使えるナップサックは、**最後（最初）に何を使ったか**で分ける。
