# ABC347 D - Popcount and XOR

[問題ページ](https://atcoder.jp/contests/abc347/tasks/abc347_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：C のビットを X と Y に分け、残りは両方に置く**

## 問題の要約

0 以上 2^60 未満の X, Y で、「1 のビットの個数」がそれぞれ a, b で、`X xor Y = C` となるものを1つ求めてください（なければ −1）。

## 考え方

ビットごとに考えます。

- C が 1 のビット：X と Y の**どちらか片方だけ**が 1
- C が 0 のビット：X と Y の**両方が 1** か、両方が 0

C の 1 の個数を c とします。両方を 1 にするビットの個数を t とすると、X の方に入れる C のビットは `a − t` 個、Y の方は `b − t` 個で、

```
(a − t) + (b − t) = c  →  t = (a + b − c) ÷ 2
```

です。できる条件は、

- `a + b − c` が 0 以上の偶数
- `a − t ≥ 0`、`b − t ≥ 0`
- t が、C の 0 のビットの個数 `60 − c` 以下

です。できるなら、下のビットから順に割り当てます。

## 小さい例で確認

入力
```text
3 4 7
```

出力
```text
（省略）答えは何通りもあります。例：28 27
```

X = 11100、Y = 11011 なら、xor は 00111 です。

## コード

```python
a, b, C = map(int, input().split())
c = bin(C).count("1")
t, odd = divmod(a + b - c, 2)
if t < 0 or odd or a < t or b < t or t > 60 - c:
    print(-1)
else:
    x_only = a - t
    X = Y = 0
    for i in range(60):
        bit = 1 << i
        if C & bit:
            if x_only > 0:
                X |= bit
                x_only -= 1
            else:
                Y |= bit
        elif t > 0:
            X |= bit
            Y |= bit
            t -= 1
    print(X, Y)
```

計算量：O(60)

## 間違えやすいところ

- 両方を 1 にするビットは、C の 0 のビットの中からしか選べません。

## 覚えておきたいこと

xor と個数の問題は、**ビットを「片方だけ」と「両方」に分けて**数える。
