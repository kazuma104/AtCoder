# ABC421 E - Yacht

[問題ページ](https://atcoder.jp/contests/abc421/tasks/abc421_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろから、一番よいキープの期待値を求める**

## 問題の要約

6つの面の数が A のさいころを5個振ります。2回まで振り直しができ（キープしたものは、そのまま）、最後に数 X を選んで「X の目の個数 × X」点をもらいます。得点の期待値の最大を求めてください。

## 考え方

面の番号（0〜5）で考えます。キープしているさいころは、「どの面が何個か」の集まり（**重複ありの組み合わせ**）で表します。5個以下なので、462 通りしかありません。

後ろから順に、

- `last[K]` = K をキープして、残りを全部振って、点を付けるときの期待値
- `middle[K]` = K をキープして、残りを振り、よいものを追加でキープしてから、もう1回振るときの期待値

とします。残り n 個を振った結果 R（これも集まり）ごとに、出る確率は `n! ÷ （同じ面の個数の階乗の積） ÷ 6^n` です。

```
middle[K] = Σ_R P(R) × max_{R の一部 r} last[K + r]
```

答えは、`K = 空` から始めた、もう1段の計算です。どの組み合わせも少ないので、全部試せます。

## 小さい例で確認

入力
```text
1 1 1 1 1 1
```

出力
```text
5.0
```

どの目も 1 なので、いつも 5 点です。

## コード

```python
from itertools import combinations, combinations_with_replacement
from math import factorial

A = list(map(int, input().split()))
rolls = []  # rolls[n] = n 個を振った結果（面の集まり、確率、キープの選び方）
for n in range(6):
    row = []
    for R in combinations_with_replacement(range(6), n):
        ways = factorial(n)
        for x in range(6):
            ways //= factorial(R.count(x))
        keep = {r for k in range(n + 1) for r in combinations(R, k)}
        row.append((R, ways / 6**n, keep))
    rolls.append(row)


def score(dice):
    points = {}
    for x in dice:
        points[A[x]] = points.get(A[x], 0) + A[x]
    return max(points.values())


last = {}
for n in range(6):
    for K in combinations_with_replacement(range(6), n):
        last[K] = sum(p * score(K + R) for R, p, _ in rolls[5 - n])


def before(table, n_max):  # もう1回前の表を作る
    new = {}
    for n in range(n_max + 1):
        for K in combinations_with_replacement(range(6), n):
            new[K] = sum(
                p * max(table[tuple(sorted(K + r))] for r in keep)
                for _, p, keep in rolls[5 - n]
            )
    return new


middle = before(last, 5)
print(before(middle, 0)[()])
```

計算量：（キープの状態 462 通り）×（振った結果 252 通り）×（キープの選び方 32 通り）以下

## 間違えやすいところ

- 違う面に同じ数が書かれていることもあります。点を付けるときは、数でまとめます。

## 覚えておきたいこと

「結果を見て選ぶ」ゲームは、**最後から順に期待値を求める**。
