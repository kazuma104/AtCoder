# ABC347 F - Non-overlapping Squares

[問題ページ](https://atcoder.jp/contests/abc347/tasks/abc347_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの正方形は、直線で分けられる**

## 問題の要約

N×N のマスから、M×M の正方形を、重ならないように3つ選びます。中の数の合計の最大値を求めてください。

- N ≤ 1000、M ≤ N ÷ 2

## 考え方

### 分け方

重ならない3つの正方形は、必ず次のどちらかの形で分けられます。

- 平行な2本の直線で、3つに分ける（縦の3段か、横の3列）
- 1本の直線で「1つ」と「2つ」に分け、2つの方を、垂直な直線でもう1度分ける（向きが4通り）

マス目を90度回して4回計算すれば、向きの違いは全部試せます。

### 準備

正方形の左上の場所 (i, j) ごとの合計 `S[i][j]` を、2次元の累積和で求めます。

- `row[i]` = 左上が i 行目にある正方形の最大
- `UL[i][j]` = 左上の場所が (i, j) 以下（上かつ左）にある正方形の最大
- `UR[i][j]` = 左上の場所が、i 以下で、j 以上の正方形の最大

### 計算

- **3段**：上の段の最大 + 真ん中の段 `row[i]` + 下の段の最大。真ん中が i のとき、上は i − M 以下、下は i + M 以上
- **下に1つ、上に2つ**：上の2つを、縦の直線で分ける。`UL[i][j] + UR[i][j + M]` の j についての最大に、`row` の i + M 以降の最大を足す

どちらも numpy の累積最大（`maximum.accumulate`）で計算できます。

## 小さい例で確認

入力
```text
7 3
3 1 4 1 5 9 2
6 5 3 5 8 9 7
9 3 2 3 8 4 6
2 6 4 3 3 8 3
2 7 9 5 0 2 8
8 4 1 9 7 1 6
9 3 9 9 3 7 5
```

出力
```text
154
```

公式の例と同じです。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
A = data[2:].reshape(N, N)
total = np.zeros((N + 1, N + 1), dtype=np.int64)
total[1:, 1:] = A.cumsum(axis=0).cumsum(axis=1)
S = total[M:, M:] - total[:-M, M:] - total[M:, :-M] + total[:-M, :-M]
n = N - M + 1
up = np.maximum.accumulate
best = 0
for _ in range(4):
    row = S.max(axis=1)
    above = up(row)  # i 以下の行での最大
    below = up(row[::-1])[::-1]  # i 以上の行での最大
    if n > 2 * M:  # 3 段に分ける
        best = max(best, (above[:n - 2 * M] + row[M:n - M] + below[2 * M:]).max())
    if n > M:  # 上に 2 つ、下に 1 つ
        columns = up(S, axis=0)
        UL = up(columns, axis=1)
        UR = up(columns[:, ::-1], axis=1)[:, ::-1]
        two = (UL[:, :n - M] + UR[:, M:]).max(axis=1)
        best = max(best, (two[:n - M] + below[M:]).max())
    S = np.rot90(S)
print(best)
```

計算量：O(N²)

## 間違えやすいところ

- 1つずつ大きいものから選ぶと、残りの置き場所がなくなって損をすることがあります。

## 覚えておきたいこと

重ならない3つの長方形は、**2本の直線で分けられる**ので、分け方ごとに最大を足す。
