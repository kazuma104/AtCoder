# ABC242 Ex - Random Painting

[問題ページ](https://atcoder.jp/contests/abc242/tasks/abc242_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：期待値の包除原理（min-max）**

## 問題の要約

N マスを、ランダムにボールを引いて `L_x〜R_x` を黒く塗っていきます。全部黒くなるまでの回数の期待値を求めてください（mod 998244353）。

- N, M ≤ 400

## 考え方

### 「全部」を「どれか1つ」に

マス i が初めて黒くなる回数を t_i とすると、知りたいのは **t_i の最大**の期待値です。次の式（min-max 包除原理）が知られています。

```
max の期待値 = Σ (空でない集合 S) (−1)^(|S|+1) × (S の中の最小の期待値)
```

S のどれか1つが塗られるまでの回数は簡単です。S のマスを1つでも塗るボールが c 個なら、1回で当たる確率は `c/M` なので、期待値は `M/c` です。

### 集合を c ごとに数える

c だけが大事なので、`dp[i][c]` = 「一番右のマスが i で、当たるボールが c 個」の集合の、符号の合計とします。

j の次に i を加えると、新しく増えるボールは「i を含むが、j は含まないもの」です。i より右のことや、j より左のことは関係ありません。

```
増える数 = (j < L ≤ i ≤ R となるボールの数)
```

dp の c の方向は、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2 2
1 1
2 2
```

出力
```text
3
```

1個目は1回、2個目は確率 1/2 なので平均2回で、合計3回です。

## コード

```python
import numpy as np

N, M = map(int, input().split())
balls = [tuple(map(int, input().split())) for _ in range(M)]
MOD = 998244353
dp = np.zeros((N + 1, M + 1), dtype=np.int64)
dp[0, 0] = -1  # 空集合（要素を 1 つ加えるごとに符号が変わる）
for i in range(1, N + 1):
    # start[l] = i を含むボールで、左端が l のものの数
    start = [0] * (N + 2)
    for l, r in balls:
        if l <= i <= r:
            start[l] += 1
    add = 0  # i を含み、j を含まないボールの数
    total = np.zeros(M + 1, dtype=np.int64)
    for j in range(i - 1, -1, -1):
        add += start[j + 1]
        total[add:] -= dp[j, :M + 1 - add]
    dp[i] = total % MOD

ans = 0
for c in range(1, M + 1):
    ans += int(dp[1:, c].sum() % MOD) * M * pow(c, MOD - 2, MOD)
print(ans % MOD)
```

計算量：O(N²M)

## 間違えやすいところ

- どのマスにも塗れるボールがあることが約束されているので、c = 0 にはなりません。

## 覚えておきたいこと

「全部そろうまで」の期待値は、**min-max 包除原理**で「どれか1つ」に変える。
