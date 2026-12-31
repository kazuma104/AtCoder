# ABC195 F - Coprime Present

[問題ページ](https://atcoder.jp/contests/abc195/tasks/abc195_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使った素数の集合**

## 問題の要約

A〜B の整数のカードから、何枚か選びます。どの2枚も互いに素である選び方は何通りですか（0枚もよい）。

- B − A ≤ 72、B ≤ 10^18

## 考え方

2つの数の両方を割り切る数は、**2つの差**も割り切ります。差は最大で72なので、共通の素因数は **72 未満の素数**しかありません（全部で20個）。

カードごとに、「割り切れる小さい素数の集合」を作ります。互いに素とは、この集合が重ならないことです。

`dp[使った素数の集合]` = 選び方の数

カードを1枚ずつ見て、集合が重ならなければ加えます。実際に出てくる集合は多くないので、辞書を使います。

## 小さい例で確認

入力
```text
2 4
```

出力
```text
6
```

{}, {2}, {3}, {4}, {2,3}, {3,4} の6通りです。

## コード

```python
A, B = map(int, input().split())
primes = [p for p in range(2, 73) if all(p % q for q in range(2, p))]

dp = {0: 1}
for x in range(A, B + 1):
    mask = 0
    for i, p in enumerate(primes):
        if x % p == 0:
            mask |= 1 << i
    new = dict(dp)  # x を選ばない
    for used, ways in dp.items():
        if used & mask == 0:
            new[used | mask] = new.get(used | mask, 0) + ways
    dp = new
print(sum(dp.values()))
```

計算量：O((B − A) × 出てくる集合の数)

## 間違えやすいところ

- 大きい数を素因数分解する必要はありません。

## 覚えておきたいこと

範囲が狭いときは、共通の約数は**差の約数**なので小さい。
