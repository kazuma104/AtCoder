# ABC145 E - All-you-can-eat

[問題ページ](https://atcoder.jp/contests/abc145/tasks/abc145_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の1つを特別扱いするナップサック**

## 問題の要約

N 種類の料理があり、食べるのに A_i 分、美味しさは B_i です。時刻 T − 0.5 以降は注文できませんが、注文済みの料理は食べられます。美味しさの合計の最大値を求めてください。

- N, T ≤ 3000

## 考え方

最後の料理だけは、時間を過ぎても食べ終わることができます。最後以外の料理の時間の合計が `T − 1` 以下なら、最後の料理を注文できます。

最後に食べるのは、選んだ中で**一番時間のかかる**料理が最善です。だから、A の小さい順に並べ、「今見ている料理を最後にする」場合を調べます。

`dp[t]` を「合計 t 分以内で食べられる美味しさの最大」とします（t は T−1 まで）。

1. `dp[T−1] + B` を答えの候補にする（この料理を最後に食べる）
2. この料理を最後以外として食べる場合で、`dp` を更新する

numpy で1行ずつ計算します。

## 小さい例で確認

入力
```text
2 60
10 10
100 100
```

出力
```text
110
```

10分の料理の後、時刻10に100分の料理を注文できます。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

N, T = map(int, input().split())
dishes = sorted(tuple(map(int, input().split())) for _ in range(N))

dp = np.zeros(T, dtype=np.int64)  # dp[0] 〜 dp[T-1]
best = 0
for a, b in dishes:
    best = max(best, int(dp[-1]) + b)  # この料理を最後に食べる
    if a < T:
        dp[a:] = np.maximum(dp[a:], dp[:-a] + b)
print(best)
```

計算量：O(NT)

## 間違えやすいところ

- 並べ替えずに DP をすると、「最後の料理」を自由に選べません。

## 覚えておきたいこと

1つだけ特別なものがあるときは、**特別にするものを並べ替えの最後にする**。
