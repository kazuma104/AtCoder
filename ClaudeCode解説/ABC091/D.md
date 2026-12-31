# ABC091 D - Two Sequences

[問題ページ](https://atcoder.jp/contests/abc091/tasks/arc092_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁ごとに考える**

## 問題の要約

長さ N の数列 a, b の、全部の組の合計 `a_i + b_j`（N² 個）の XOR を求めてください。

- N ≤ 2×10^5、数は 2^28 未満

## 考え方

### 桁ごとに数える

XOR は、桁ごとに「1の個数が奇数か偶数か」で決まります。だから、2進数の桁 k ごとに、`a_i + b_j` の k 桁目が1になる組の数を数えます。

### k 桁目が1になる条件

k 桁目に関係するのは、下から k+1 桁だけです。T = 2^k として、a と b を `2T` で割った余りにします。すると合計は 4T 未満なので、k 桁目が1になるのは、次のどちらかです。

```
T ≤ 合計 < 2T  または  3T ≤ 合計 < 4T
```

### 組を数える

b を並べ替えておけば、a ごとに、範囲に入る b の個数が二分探索で分かります。必要なのは次の個数の合計です。

```
(T 以上) − (2T 以上) + (3T 以上)
```

29桁 × 20万個になるので、numpy の `searchsorted`（まとめて二分探索）を使います。

## 小さい例で確認

入力
```text
2
1 2
3 4
```

出力
```text
2
```

合計は 4, 5, 5, 6 です。4 xor 5 xor 5 xor 6 = 2 です。

## コード

```python
import numpy as np

N = int(input())
a = np.array(input().split(), dtype=np.int64)
b = np.array(input().split(), dtype=np.int64)

ans = 0
for k in range(29):
    T = 1 << k
    x = np.sort(a % (2 * T))
    y = np.sort(b % (2 * T))

    def at_least(value):
        # x + y が value 以上の組の数
        return int((N - np.searchsorted(y, value - x)).sum())

    count = at_least(T) - at_least(2 * T) + at_least(3 * T)
    if count % 2 == 1:
        ans |= T
print(ans)
```

計算量：O(29 × N log N)

## 間違えやすいところ

- 足し算では繰り上がりがあるので、a と b の k 桁目だけを見ても分かりません。下の桁も必要です。

## 覚えておきたいこと

XOR は**桁ごとに、1の個数の偶奇**を数える。
