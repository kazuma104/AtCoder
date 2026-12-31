# ABC317 F - Nim

[問題ページ](https://atcoder.jp/contests/abc317/tasks/abc317_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上の桁から決めて、余りを覚える**

## 問題の要約

`1 ≤ X_i ≤ N`、X_i が A_i の倍数、`X_1 XOR X_2 XOR X_3 = 0` を満たす組 (X_1, X_2, X_3) は何通りですか（998244353 で割った余り）。

- N ≤ 10^18、A_i ≤ 10

## 考え方

3つの数を、2進数の**上の桁から同時に**決めていきます（桁 DP）。

### 状態

- 3つの数それぞれを、A_i で割った余り（`10 × 10 × 10` 通り以下）
- 3つの数それぞれが、今まで N とぴったり同じか、もう小さいか（8通り）

1つの桁で選べる (b_1, b_2, b_3) は、XOR が 0 になる `000, 011, 101, 110` の4通りです。

60桁 × 8000 状態 × 4 で、約190万回です。

### 0 を除く

X_i は1以上なので、0 を含むものを引きます。1つが 0 なら、残りの2つは同じ数です。X_1 = 0 のとき、X_2 = X_3 は `A_2` と `A_3` の最小公倍数の倍数で、1以上のものは `N ÷ lcm`（切り捨て）個です。3つの場合を引き、さらに「全部 0」の1通りを引きます。

## 小さい例で確認

入力
```text
13 2 3 5
```

出力
```text
4
```

(6,3,5), (6,12,10), (12,6,10), (12,9,5) です。

## コード

```python
from math import lcm


def main():
    N, *A = map(int, input().split())
    MOD = 998244353
    a, b, c = A
    dp = {(0, 0, 0, 7): 1}  # 余り 3 つと、N とぴったり同じかのビット
    choices = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
    for k in range(N.bit_length() - 1, -1, -1):
        top = N >> k & 1
        # 同じかのビット t と選び方から、次の t を先に計算する
        table = []
        for t in range(8):
            row = []
            for p in choices:
                new = 0
                for i in range(3):
                    if t >> i & 1:
                        if p[i] > top:
                            break
                        if p[i] == top:
                            new |= 1 << i
                else:
                    row.append((*p, new))
            table.append(row)
        new = {}
        for (x, y, z, t), ways in dp.items():
            for p, q, r, s in table[t]:
                key = ((2 * x + p) % a, (2 * y + q) % b, (2 * z + r) % c, s)
                new[key] = (new.get(key, 0) + ways) % MOD
        dp = new
    ans = sum(ways for (x, y, z, t), ways in dp.items() if x == y == z == 0)
    ans -= 1 + N // lcm(a, b) + N // lcm(b, c) + N // lcm(a, c)
    print(ans % MOD)


main()
```

計算量：O(60 × 8 × A_1 A_2 A_3 × 4)

## 間違えやすいところ

- 「0 が2つだけ」ということはありません（残りも 0 になる）。

## 覚えておきたいこと

XOR と倍数の条件は、**2進数の桁 DP** で、余りを状態に持つ。
