# ABC060 D - Simple Knapsack

[問題ページ](https://atcoder.jp/contests/abc060/tasks/arc073_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重さの種類が少ないナップサック**

## 問題の要約

N 個の品物（重さ w、価値 v）から、重さの合計が W 以下になるように選び、価値を最大にしてください。重さはすべて、1つ目の重さ以上、1つ目 + 3 以下です。

- N ≤ 100、W ≤ 10^9

## 考え方

### 重さは4種類しかない

重さは `w1, w1+1, w1+2, w1+3` のどれかです。W が大きいので普通のナップサック DP はできませんが、この特徴を使います。

### 個数を決める

同じ重さの品物なら、**価値の大きい順**に選ぶのが最善です。だから、重さごとに「何個選ぶか」だけ決めれば十分です。

4種類の個数の組は、最も多い 25個ずつの場合でも 26^4 = 約46万通りです。さらに、最後の1種類は「残りの重さで入るだけ入れる」のが最善なので、3種類の個数だけを全部試せば済みます。

価値の合計は、累積和を作っておくとすぐに求まります。

## 小さい例で確認

入力
```text
4 6
2 1
3 4
4 10
3 4
```

出力
```text
11
```

重さ2（価値1）と重さ4（価値10）で、合計の重さは6、価値は11です。

## コード

```python
from itertools import accumulate

N, W = map(int, input().split())
groups = [[] for _ in range(4)]
for i in range(N):
    w, v = map(int, input().split())
    if i == 0:
        base = w
    groups[w - base].append(v)

# best[k][c] = 重さ base+k の品物から、価値の高い順に c 個選んだ合計
best = [[0] + list(accumulate(sorted(g, reverse=True))) for g in groups]

ans = 0
for a in range(len(best[0])):
    for b in range(len(best[1])):
        for c in range(len(best[2])):
            rest = W - a * base - b * (base + 1) - c * (base + 2)
            if rest < 0:
                break
            # 最後の種類は、入るだけ入れる
            d = min(rest // (base + 3), len(best[3]) - 1)
            ans = max(ans, best[0][a] + best[1][b] + best[2][c] + best[3][d])
print(ans)
```

計算量：O((N/3)³) 以下

## 間違えやすいところ

- 「重さあたりの価値が高い順」に選ぶ方法は、最善にならないことがあります。
- 選ばない（0個）場合も忘れずに試します。

## 覚えておきたいこと

種類が少ないなら、**種類ごとの個数**を全部試す。
