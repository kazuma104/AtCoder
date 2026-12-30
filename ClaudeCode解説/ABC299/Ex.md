# ABC299 Ex - Dice Sum Infinity

[問題ページ](https://atcoder.jp/contests/abc299/tasks/abc299_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：目標を少し通りすぎた状態を、未知数にする**

## 問題の要約

サイコロを振って、出た目の合計を X とします。X − R が 10^9 の倍数になったら終わります。振る回数の期待値を求めてください（mod 998244353）。

- 0 < R < 10^9

## 考え方

`P = 10^9` とします。`E(d)` = 「次の目標まで、あと d のとき」の、残りの回数の期待値とします。

1回振ると、d が 1〜6 減ります。

```
E(d) = 1 + (E(d−1) + E(d−2) + … + E(d−6)) ÷ 6
E(0) = 0（終わり）
```

目標を j だけ通りすぎると、次の目標まで `P − j` なので、`E(−j) = E(P − j)`（j = 1〜5）です。

### 未知数を5つ置く

`e_j = E(P − j)`（j = 1〜5）を、まだ分からない数とします。`E(0)` と `E(−1)〜E(−5)` が決まれば、E(1), E(2), … は順に計算できます。1つ進む計算は、7×7 の行列を掛けることなので、`P − 1` 回進んだ結果は、行列の累乗で求まります。

すると、`E(P − 1), …, E(P − 5)` が `e_1〜e_5` の1次式で表されます。これがまた `e_1〜e_5` と同じなので、5つの未知数の**連立方程式**になります。

解いたら、もう一度行列を使って `E(R)` を求めます。

## 小さい例で確認

入力
```text
1
```

出力
```text
291034221
```

最初に 1 が出れば1回で終わりますが、そうでなければ、次の目標まで約10億進みます。

## コード

```python
MOD = 998244353
P = 10**9


def multiply(X, Y):
    columns = list(zip(*Y))
    return [[sum(a * b for a, b in zip(row, col)) % MOD for col in columns] for row in X]


def power(X, n):
    result = [[int(i == j) for j in range(7)] for i in range(7)]
    while n > 0:
        if n & 1:
            result = multiply(result, X)
        X = multiply(X, X)
        n >>= 1
    return result


R = int(input())
sixth = pow(6, MOD - 2, MOD)
# (E(d), E(d-1), ..., E(d-5), 1) → (E(d+1), E(d), ..., E(d-4), 1)
step = [[0] * 7 for _ in range(7)]
step[0] = [sixth] * 6 + [1]
for i in range(1, 6):
    step[i][i - 1] = 1
step[6][6] = 1

# e_j = M[j-1][1]*e_1 + ... + M[j-1][5]*e_5 + M[j-1][6]
M = power(step, P - 1)
rows = [[(int(i == j) - M[i][j + 1]) % MOD for j in range(5)] + [M[i][6]] for i in range(5)]
for c in range(5):  # 掃き出し法
    p = next(i for i in range(c, 5) if rows[i][c])
    rows[c], rows[p] = rows[p], rows[c]
    inv = pow(rows[c][c], MOD - 2, MOD)
    rows[c] = [x * inv % MOD for x in rows[c]]
    for i in range(5):
        if i != c:
            t = rows[i][c]
            rows[i] = [(x - t * y) % MOD for x, y in zip(rows[i], rows[c])]
start = [0] + [row[5] for row in rows] + [1]
last = power(step, R)[0]
print(sum(a * b for a, b in zip(last, start)) % MOD)
```

計算量：O(7³ log P)

## 間違えやすいところ

- 目標を通りすぎても終わりではなく、次の目標を目指します。

## 覚えておきたいこと

輪のようにもどってくる期待値は、**分からない値を文字で置いて、1周して連立方程式**にする。
