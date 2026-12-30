# ABC323 E - Playlist

[問題ページ](https://atcoder.jp/contests/abc323/tasks/abc323_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：曲が始まる時刻の確率を求める**

## 問題の要約

長さ T_i 秒の N 曲から、1曲をランダムに選んで再生することを繰り返します。`X + 0.5` 秒後に、曲 1 が流れている確率を求めてください（mod 998244353）。

- N ≤ 1000、X ≤ 10^4

## 考え方

`p[t]` = 「ちょうど時刻 t に、新しい曲が始まる確率」とします。`p[0] = 1` です。

時刻 t に始まる曲は、`1/N` の確率で曲 i なので、次は時刻 `t + T_i` に始まります。だから、

```
p[t + T_i] に p[t] ÷ N を足す
```

を、t の小さい順に行います。

`X + 0.5` 秒後に曲 1 が流れているのは、曲 1 が始まった時刻 t が、`t ≤ X < t + T_1` のときです。答えは、この範囲の `p[t] ÷ N` の合計です。

長さごとの曲の個数を数えておくと、numpy でまとめて計算できます。

## 小さい例で確認

入力
```text
3 6
3 5 6
```

出力
```text
369720131
```

曲1が始まる時刻は 4, 5, 6 が候補で、5 と 6 に始まる可能性があります。

## コード

```python
import numpy as np

N, X = map(int, input().split())
T = list(map(int, input().split()))
MOD = 998244353
inv = pow(N, MOD - 2, MOD)
count = np.zeros(X + 1, dtype=np.int64)  # 長さごとの曲の個数
for t in T:
    if t <= X:
        count[t] += 1
p = np.zeros(X + 1, dtype=np.int64)
p[0] = 1
for t in range(X):
    x = int(p[t]) * inv % MOD
    if x:
        p[t:] = (p[t:] + x * count[:X + 1 - t]) % MOD
print(int(p[max(0, X - T[0] + 1):].sum()) % MOD * inv % MOD)
```

計算量：O(X²)

## 間違えやすいところ

- 時刻 t に始まる確率なので、いろいろな t の p を足しても 1 にはなりません。

## 覚えておきたいこと

繰り返しの確率は、**「その時刻に始まる確率」**を順に求める。
