# ABC212 E - Safety Journey

[問題ページ](https://atcoder.jp/contests/abc212/tasks/abc212_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：通れない道だけを引く**

## 問題の要約

N 個の都市は、M 本を除いて、全部お互いに道でつながっています。都市 1 から出発し、K 日後に都市 1 に戻る旅は何通りですか（998244353 で割った余り）。

- N, M, K ≤ 5000

## 考え方

`dp[v]` = 今日、都市 v にいる方法の数、とします。

次の日に都市 v に来られるのは、「v 自身」と「道が使えない相手」を除いた全部の都市からです。使える道は約1250万本もありますが、**使えない道は 5000 本**しかありません。

```
新しい dp[v] = (dp の合計) − dp[v] − (v との道が使えない都市の dp の合計)
```

1日の計算は O(N + M) なので、全部で約7500万回です。numpy を使ってまとめて計算します。

`np.bincount` は、「番号ごとに値を合計する」関数です。使えない道について、行き先の都市ごとに合計します。

## 小さい例で確認

入力
```text
3 1 3
2 3
```

出力
```text
0
```

2 と 3 の道がないので、1→2→1→? と動き、3日目に1には戻れません。

## コード

```python
import numpy as np

N, M, K = map(int, input().split())
MOD = 998244353
U, V = [], []
for _ in range(M):
    u, v = map(int, input().split())
    U += [u - 1, v - 1]  # 両方の向き
    V += [v - 1, u - 1]
U = np.array(U, dtype=np.int64)
V = np.array(V, dtype=np.int64)

dp = np.zeros(N, dtype=np.int64)
dp[0] = 1
for _ in range(K):
    broken = np.bincount(V, weights=dp[U], minlength=N).astype(np.int64)
    dp = (dp.sum() - dp - broken) % MOD
print(int(dp[0]))
```

計算量：O(K(N + M))

## 間違えやすいところ

- 使える道を全部たどると、K 倍して約1250億回になります。

## 覚えておきたいこと

ほとんど全部つながっているなら、**全体から、つながっていない分を引く**。
