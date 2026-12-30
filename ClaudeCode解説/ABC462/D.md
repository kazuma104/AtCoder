# ABC462 D - Accomplice

[問題ページ](https://atcoder.jp/contests/abc462/tasks/abc462_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：犯行を始められる時刻ごとに、人数を数える**

## 問題の要約

人 i は、時刻 S_i から T_i まで館にいました。2人の犯人が、整数の時刻 x から x + D まで、ずっと館にいて犯行をしました。あり得る「2人の組と x」は何通りですか。

- N ≤ 2×10^5、時刻は 10^6 以下

## 考え方

人 i が犯人になれる x は、`S_i ≤ x` かつ `x + D ≤ T_i`、つまり **`S_i ≤ x ≤ T_i − D`** です。

x を決めると、なれる人が c 人なら、2人の選び方は `c (c − 1) ÷ 2` 通りです。

x ごとの c は、「区間に 1 を足す」ことを全員分行えば求まります。始まりで +1、終わりの次で −1 をしておき、最後に累積和を取ります（**いもす法**）。

## 小さい例で確認

入力
```text
3 2
1 5
2 4
3 9
```

出力
```text
2
```

x の範囲は 1〜3, 2〜2, 3〜7 です。x = 2 に 1 組、x = 3 に 1 組です。

## コード

```python
import sys
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
N, D = data[0], data[1]
change = [0] * (10**6 + 2)
for s, t in zip(data[2::2], data[3::2]):
    if s <= t - D:
        change[s] += 1
        change[t - D + 1] -= 1
print(sum(c * (c - 1) // 2 for c in accumulate(change)))
```

計算量：O(N + 時刻の最大)

## 間違えやすいところ

- 館にいた時間が D より短い人は、犯人になれません。

## 覚えておきたいこと

「組と時刻」の数え上げは、**時刻を決めて、人数から組を計算**する。
