# ABC074 D - Restoring Road Network

[問題ページ](https://atcoder.jp/contests/abc074/tasks/arc083_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最短距離の表から復元**

## 問題の要約

N×N の「都市間の最短距離」とされる表があります。この表になる道路があるか判定し、あれば道路の長さの合計の最小値を求めてください。なければ −1 です。

- N ≤ 300

## 考え方

都市 i と j について、別の都市 k を経由した距離 `A[i][k] + A[k][j]` を調べます。

- **A[i][j] より小さい** k がある → もっと近い道があることになり、表が矛盾しているので −1
- **A[i][j] と等しい** k がある → k を通れば同じ距離で行けるので、i と j の直通の道路は**いらない**
- どの k でも A[i][j] より大きい → 直通の道路が必ず**必要**

必要な道路の長さを全部足します。

3重ループで 300³ = 2700万回になるので、行列の計算をまとめて行う **numpy** を使います。k ごとに、全部の (i, j) を一度に調べます。

## 小さい例で確認

入力
```text
3
0 1 3
1 0 2
3 2 0
```

出力
```text
3
```

1→3 は 2 を通ると 1+2 = 3 で同じなので、直通は不要です。道路は 1 と 2 で合計3です。

## コード

```python
import numpy as np

N = int(input())
A = np.array([list(map(int, input().split())) for _ in range(N)])

needed = ~np.eye(N, dtype=bool)  # 直通の道路が必要か（自分自身は不要）
ok = True
for k in range(N):
    through = A[:, k:k + 1] + A[k:k + 1, :]  # k を経由した距離
    if (through < A).any():  # もっと近い道がある
        ok = False
        break
    same = through == A
    same[k, :] = False  # k 自身が端のときは経由ではない
    same[:, k] = False
    needed &= ~same

print(int(A[needed].sum()) // 2 if ok else -1)
```

計算量：O(N³)

## 間違えやすいところ

- k が i や j と同じときは「経由」ではありません。必ず等しくなるので、除かないと全部不要になってしまいます。
- (i, j) と (j, i) を両方足しているので、最後に2で割ります。

## 覚えておきたいこと

直通の道が必要なのは、**どの経由地でも遠回りになる**とき。
