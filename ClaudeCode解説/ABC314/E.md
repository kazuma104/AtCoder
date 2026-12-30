# ABC314 E - Roulettes

[問題ページ](https://atcoder.jp/contests/abc314/tasks/abc314_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0 が出たらやり直し、を式で消す**

## 問題の要約

N 台のルーレットがあり、i 番目は C_i 円で、P_i 個の数のどれかが同じ確率で出て、そのポイントをもらえます。M ポイント以上になるまでの金額の期待値を最小にしてください。

- N, M, P_i ≤ 100

## 考え方

`f(m)` = あと m ポイント必要なときの、金額の期待値の最小とします。`f(0 以下) = 0` です。

ルーレット i を選ぶと、

```
f(m) = C_i + (1/P_i) × Σ_j f(m − S_{i,j})
```

ですが、`S = 0` のものがあると、右辺にも f(m) が出てきます。0 が z 個あるとして、f(m) について解くと、

```
f(m) = ( C_i × P_i + Σ_{S > 0} f(m − S) ) ÷ (P_i − z)
```

となります（「0 以外が出るまで回し続ける」と考えたのと同じ）。

m の小さい順に、全部のルーレットの中の最小値を計算します。

## 小さい例で確認

入力
```text
2 5
10 2 1 0
30 1 3
```

出力
```text
60.000000000000000
```

1台目だけなら、1点につき平均20円で、5点に 100 円かかります。2台目を2回使えば 60 円で、これが最小です。

## コード

```python
N, M = map(int, input().split())
roulettes = []
for _ in range(N):
    c, p, *s = map(int, input().split())
    positive = [x for x in s if x > 0]
    roulettes.append((c * p, positive))
f = [0.0] * (M + 1)
for m in range(1, M + 1):
    f[m] = min(
        (cost + sum(f[m - x] for x in s if x < m)) / len(s) for cost, s in roulettes
    )
print(f"{f[M]:.15f}")
```

計算量：O(M × P の合計)

## 間違えやすいところ

- m をこえるポイントが出たら、残りは 0 です。

## 覚えておきたいこと

「何も変わらない」ことがある期待値は、**自分自身を移項して**解く。
