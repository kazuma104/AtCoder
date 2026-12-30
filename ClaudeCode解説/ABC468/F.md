# ABC468 F - Chmax

[問題ページ](https://atcoder.jp/contests/abc468/tasks/abc468_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい方は自動で決まる。小さい方だけを状態にする**

## 問題の要約

順列 P を前から見て、変数 x, y（最初は 0）のどちらかを選び、P_k の方が大きければ、置きかえて 1 点もらいます。点数の最大を求めてください。

- N ≤ 5×10^5

## 考え方

x と y の大きい方は、いつも「今までの最大 M」です。だから、覚えるのは**小さい方の値 s** だけで、`dp[s]` = 点数の最大、とします。

### 次の数 p

**p > M（新しい最大）**：どちらに使っても 1 点です。

- 大きい方を p にする：s はそのままで 1 点。`dp` 全体に 1 を足す
- 小さい方を p にする：前の最大 M が、小さい方になる。`dp[M] = （前の dp の最大） + 1`

**p < M**：小さい方が p より小さければ、1 点もらえます。

- `dp[p] = max_{s<p} dp[s] + 1`
- 使わないときは、大きい方に当てる（変わらない）

「全体に 1 を足す」のは、1つの変数で覚えます。「p より小さい所の最大」は **BIT** で求めます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
3 1 2 4
```

出力
```text
4
```

3 を x に、1, 2 を y に、4 をどちらかに使います。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    NONE = -(1 << 60)
    bit = [NONE] * (N + 2)  # 場所 s + 1 に dp[s] - plus を置く
    i = 1
    while i <= N + 1:
        bit[i] = 0
        i += i & -i
    plus = 0
    M = 0
    best = 0  # dp の最大 - plus
    for p in data[1:]:
        if p > M:
            x = best  # 全体に 1 を足した後の、dp[M] - plus
            plus += 1
            i = M + 1
            M = p
        else:
            x = NONE
            i = p
            while i:
                if bit[i] > x:
                    x = bit[i]
                i &= i - 1
            x += 1
            if x > best:
                best = x
            i = p + 1
        while i <= N + 1:
            if bit[i] < x:
                bit[i] = x
            i += i & -i
    print(best + plus)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- p < M のとき、x が大きい方でも小さい方でも同じなので、区別しません。

## 覚えておきたいこと

2つの最大を持つ問題は、**大きい方は決まっている**。小さい方だけを状態にする。
