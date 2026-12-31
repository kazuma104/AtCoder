# ABC325 F - Sensor Optimization Dilemma

[問題ページ](https://atcoder.jp/contests/abc325/tasks/abc325_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：センサー1の個数ごとに、センサー2の最小の個数を持つ**

## 問題の要約

長さ D_i の区間が N 個あり、2種類のセンサー（長さ L_j、価格 C_j、最大 K_j 個）で全部をおおいます。価格の合計の最小値を求めてください（無理なら −1）。

- N ≤ 100、K_j ≤ 1000

## 考え方

`dp[j]` = 「センサー1を合わせて j 個使って、今までの区間を全部おおうときの、**センサー2の最小の個数**」とします。

センサー1の個数を決めれば、センサー2は少ないほど良いので、最小だけを覚えればよいです。

長さ D の区間に、センサー1を a 個使うと、残りの長さは `max(0, D − a L_1)` なので、センサー2は

```
need(a) = （残りの長さ） ÷ L_2 （切り上げ）
```

個必要です。

```
新しい dp[j] = min_a ( dp[j − a] + need(a) )
```

`100 × 1000 × 1000` = 1億回ですが、numpy で a ごとにまとめると、10万回の配列の計算で済みます。

最後に、`dp[j] ≤ K_2` となる j について、`j C_1 + dp[j] C_2` の最小を求めます。

## 小さい例で確認

入力
```text
3
3 5 10
4 3 3
2 2 6
```

出力
```text
17
```

センサー1を3個、センサー2を4個使います。

## コード

```python
import numpy as np

N = int(input())
D = list(map(int, input().split()))
L1, C1, K1 = map(int, input().split())
L2, C2, K2 = map(int, input().split())
INF = 10**9
dp = np.full(K1 + 1, INF, dtype=np.int64)
dp[0] = 0
for d in D:
    new = np.full(K1 + 1, INF, dtype=np.int64)
    for a in range(K1 + 1):
        rest = max(0, d - a * L1)
        need = -(-rest // L2)
        np.minimum(new[a:], dp[:K1 + 1 - a] + need, out=new[a:])
        if rest == 0:
            break
    dp = new
ok = dp <= K2
if ok.any():
    print(int((np.arange(K1 + 1) * C1 + dp * C2)[ok].min()))
else:
    print(-1)
```

計算量：O(N K_1²)

## 間違えやすいところ

- 金額を dp の値にすると、センサー2の個数の制限を守れているか分からなくなります。

## 覚えておきたいこと

2種類の個数に制限があるときは、**片方の個数を番号、もう片方の最小の個数を値**にする。
