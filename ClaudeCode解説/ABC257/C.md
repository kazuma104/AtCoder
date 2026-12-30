# ABC257 C - Robot Takahashi

[問題ページ](https://atcoder.jp/contests/abc257/tasks/abc257_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：体重の順に、境目を動かす**

## 問題の要約

N 人の体重と、子供か大人かが分かっています。境目 X を決めて、X 未満を子供、X 以上を大人と判定するとき、正しく判定できる人数の最大値を求めてください。

- N ≤ 2×10^5

## 考え方

X をとても小さくすると、全員が大人と判定されるので、正解は**大人の人数**です。

ここから X を大きくしていくと、体重の軽い順に、判定が「子供」に変わります。

- 本当に子供 → 正解が1増える
- 本当は大人 → 正解が1減る

体重の同じ人は**同時に**変わるので、同じ体重の人を全部処理してから、最大値を更新します。

## 小さい例で確認

入力
```text
4
1010
60 40 70 50
```

出力
```text
4
```

50 と 60 の間を境目にすると、全員正解です。

## コード

```python
from itertools import groupby

N = int(input())
S = input()
W = list(map(int, input().split()))
now = S.count("1")
best = now
people = sorted(zip(W, S))
for _, group in groupby(people, key=lambda p: p[0]):
    for _, s in group:
        now += 1 if s == "0" else -1
    best = max(best, now)
print(best)
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ体重の人の途中で更新すると、実際にはできない境目を数えてしまいます。

## 覚えておきたいこと

境目を決める問題は、**並べ替えて境目を1つずつ動かす**。
