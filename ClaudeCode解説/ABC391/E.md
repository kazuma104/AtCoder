# ABC391 E - Hierarchical Majority Vote

[問題ページ](https://atcoder.jp/contests/abc391/tasks/abc391_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：多数決の木を、下から順に計算する**

## 問題の要約

長さ 3^N の 0/1 の列に、「3つずつまとめて、多い方の値にする」を N 回行うと、1つの値になります。その値を変えるために、元の列の何か所を変える必要がありますか（最小）。

- N ≤ 13

## 考え方

まとめていく様子は、3つずつ枝分かれした木になります。下から順に、次の2つを計算します。

- `value` = その場所の値
- `cost` = その場所の値を変えるために、変える必要のある最小の個数

一番下では、cost は 1 です。

3つをまとめるとき、多い方の値を v とすると、結果を変えるには、v を1つか2つ減らして、v が1つ以下になるようにします。

- 3つとも v：**2つ**変える必要があるので、cost の小さい方から2つの和
- 2つが v：その**2つのうちの1つ**を変えればよいので、小さい方

全部の要素数は `3^13 + 3^12 + …` ≒ 240万なので、間に合います。

## 小さい例で確認

入力
```text
2
010011101
```

出力
```text
1
```

010 → 0、011 → 1、101 → 1 で、1 になります。011 の 1 を1つ変えれば 0 になります。

## コード

```python
N = int(input())
value = list(map(int, input()))
cost = [1] * len(value)
while len(value) > 1:
    new_value = []
    new_cost = []
    for i in range(0, len(value), 3):
        v = 1 if value[i] + value[i + 1] + value[i + 2] >= 2 else 0
        c = sorted([cost[j] for j in range(i, i + 3) if value[j] == v])
        new_value.append(v)
        new_cost.append(c[0] + c[1] if len(c) == 3 else c[0])
    value, cost = new_value, new_cost
print(cost[0])
```

計算量：O(3^N)

## 間違えやすいところ

- 元の列の 1 の個数を数えるだけでは、求まりません。

## 覚えておきたいこと

くり返しまとめる計算は、**「結果の値」と「それを変えるコスト」**を、下から順に求める。
