# ABC368 E - Train Delay

[問題ページ](https://atcoder.jp/contests/abc368/tasks/abc368_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：時刻の順に、街ごとの一番遅い到着を覚える**

## 問題の要約

M 本の電車（街 A_i を時刻 S_i に出て、街 B_i に T_i に着く）があります。電車 1 が X_1 遅れるとき、元々できた乗りかえが全部できるように、他の電車を遅らせます。遅れの合計が最小になる X_2, …, X_M を求めてください。

- N, M ≤ 2×10^5

## 考え方

電車 j は、乗りかえる元の電車（`B_i = A_j`、`T_i ≤ S_j`）が全部着くまで待てばよいので、

```
X_j = max( 0, max_i (T_i + X_i) − S_j )
```

が最小です。

元の時刻の順に、「出発」と「到着」のできごとを見ていきます。

- 到着（電車 i）：街 B_i の `late[B_i]` を、`T_i + X_i` との大きい方にする
- 出発（電車 j）：`X_j = max(0, late[A_j] − S_j)` に決める（電車 1 は X_1 のまま）

同じ時刻なら、**到着を先に**見ます（ちょうど同じ時刻でも乗りかえられるため）。電車の出発は必ず到着より前なので、到着を見るときには X_i が決まっています。

## 小さい例で確認

入力
```text
3 3 5
1 2 1 4
2 3 5 9
3 1 9 12
```

出力
```text
4 4
```

電車 1 は 9 に着くので、電車 2 は 4 遅れ、13 に着きます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, X1 = data[:3]
    A, B, S, T = data[3::4], data[4::4], data[5::4], data[6::4]
    events = []
    for i in range(M):
        events.append((S[i], 1, i))  # 出発
        events.append((T[i], 0, i))  # 到着
    events.sort()
    late = [0] * (N + 1)
    X = [0] * M
    X[0] = X1
    for time, kind, i in events:
        if kind == 0:
            late[B[i]] = max(late[B[i]], time + X[i])
        elif i > 0:
            X[i] = max(0, late[A[i]] - time)
    print(*X[1:])


main()
```

計算量：O(M log M)

## 間違えやすいところ

- 乗りかえの組を全部書き出すと、多すぎます。街ごとの最大だけで十分です。

## 覚えておきたいこと

時刻のある問題は、**できごとを時刻の順に**処理する。同じ時刻の順番にも注意。
