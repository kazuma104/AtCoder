# ABC265 B - Explore

[問題ページ](https://atcoder.jp/contests/abc265/tasks/abc265_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部屋を順に進む**

## 問題の要約

N 個の部屋を順に進みます。部屋 i から次へは持ち時間 A_i を使い、0 以下になる移動はできません。M 個のボーナス部屋 X_i に着くと、Y_i 増えます。部屋 N に着けるなら `Yes`、着けないなら `No` を出力してください。

- N ≤ 10^5

## 考え方

ボーナスを、部屋の番号ごとのリストに入れておきます。1 部屋ずつ、「A_i を引く → 0 以下なら失敗 → 着いた部屋のボーナスを足す」をくり返します。

## 小さい例で確認

入力
```text
4 1 10
5 7 5
2 10
```

出力
```text
Yes
```

10 → 5 → 15 → 8 → 3 です。

## コード

```python
N, M, T = map(int, input().split())
A = list(map(int, input().split()))
bonus = [0] * (N + 1)
for _ in range(M):
    x, y = map(int, input().split())
    bonus[x] = y
ok = True
for i in range(N - 1):
    T -= A[i]
    if T <= 0:
        ok = False
        break
    T += bonus[i + 2]
print("Yes" if ok else "No")
```

計算量：O(N + M)

## 間違えやすいところ

- 着く前にボーナスを足してはいけません。ちょうど 0 も失敗です。

## 覚えておきたいこと

番号のついたできごとは、**番号ごとのリスト**に入れておく。
