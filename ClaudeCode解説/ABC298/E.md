# ABC298 E - Unfair Sugoroku

[問題ページ](https://atcoder.jp/contests/abc298/tasks/abc298_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2人の場所と、どちらの番か**

## 問題の要約

高橋さんは地点 A から 1〜P の、青木さんは地点 B から 1〜Q のサイコロを交互に振って進みます。先に地点 N に着いた方の勝ちです（N をこえたら N）。高橋さんが先に振るとき、勝つ確率を求めてください（mod 998244353）。

- N ≤ 100、P, Q ≤ 10

## 考え方

状態は、「高橋さんの場所 a、青木さんの場所 b、どちらの番か」の3つです。

`first[a][b]` = 高橋さんの番のときの、高橋さんが勝つ確率
`second[a][b]` = 青木さんの番のときの、高橋さんが勝つ確率

とすると、

```
first[a][b]  = (second[a+1][b] + … + second[a+P][b]) ÷ P
second[a][b] = (first[a][b+1] + … + first[a][b+Q]) ÷ Q
```

（N をこえたら N と考える）。

終わりは、a = N なら 1、b = N なら 0 です。a と b の大きい方から順に計算します。

## 小さい例で確認

入力
```text
4 2 3 3 2
```

出力
```text
665496236
```

最初に 2 か 3 が出れば勝ち（確率 2/3）。1 のときは、青木さんが次で必ず着きます。

## コード

```python
N, A, B, P, Q = map(int, input().split())
MOD = 998244353
inv_p = pow(P, MOD - 2, MOD)
inv_q = pow(Q, MOD - 2, MOD)
first = [[0] * (N + 1) for _ in range(N + 1)]
second = [[0] * (N + 1) for _ in range(N + 1)]
for b in range(N):
    first[N][b] = second[N][b] = 1
for a in range(N - 1, 0, -1):
    for b in range(N - 1, 0, -1):
        first[a][b] = sum(second[min(a + i, N)][b] for i in range(1, P + 1)) * inv_p % MOD
        second[a][b] = sum(first[a][min(b + i, N)] for i in range(1, Q + 1)) * inv_q % MOD
print(first[A][B])
```

計算量：O(N²(P + Q))

## 間違えやすいところ

- `first[a][b]` は `second[a+1 以上][b]`、`second[a][b]` は `first[a][b+1 以上]` を使うので、大きい方から計算すれば、必要な値がそろっています。

## 覚えておきたいこと

交互に進むゲームの確率は、**2人の状態と番**を状態にして、終わりから計算する。
