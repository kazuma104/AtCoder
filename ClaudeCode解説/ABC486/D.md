# ABC486 D - Monsters

[問題ページ](https://atcoder.jp/contests/abc486/tasks/abc486_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：レベルごとの、体力の最小を持つ**

## 問題の要約

N 体のモンスター（レベル L_i、強さ P_i）が順に来ます。最初の自分のレベルは 1 で、L_i 以上のときだけ、体力 P_i を使って倒すことができ、レベルが 1 上がります。戦わなくてもかまいません。N 番目を倒すまでの体力の合計の最小を求めてください（倒せなければ −1）。

- N ≤ 6000

## 考え方

```
dp[l] = 今のレベルが l になるための、体力の合計の最小
```

モンスター i が来たとき、`l ≥ L_i` の全部で、

```
dp[l + 1] = min( dp[l + 1], dp[l] + P_i )
```

とします。答えは、最後のモンスターの前の `min_{l ≥ L_N} dp[l] + P_N` です。

O(N²) = 3600 万回です。numpy なら、1 体ごとの計算がまとめてできます。

## 小さい例で確認

入力
```text
3
1 5
1 2
2 3
```

出力
```text
5
```

2 番目を倒してレベル 2 になり、3 番目を倒します。

## コード

```python
import sys
import numpy as np

data = list(map(int, sys.stdin.read().split()))
N = data[0]
INF = 1 << 60
dp = np.full(N + 2, INF, dtype=np.int64)
dp[1] = 0
for i in range(N):
    level, power = data[2 * i + 1], data[2 * i + 2]
    if level > N:
        continue
    if i < N - 1:
        dp[level + 1:] = np.minimum(dp[level + 1:], dp[level:-1] + power)
best = int(dp[level:].min()) if level <= N else INF
print(best + power if best < INF else -1)
```

計算量：O(N²)

## 間違えやすいところ

- レベルを上げるには、強いモンスターと戦う必要があることもあります。

## 覚えておきたいこと

「戦うか戦わないか」は、**今のレベル（倒した数）を状態**にした DP。
