# ABC366 D - Cuboid Sum Query

[問題ページ](https://atcoder.jp/contests/abc366/tasks/abc366_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3次元の累積和**

## 問題の要約

N×N×N の数の表があります。直方体の範囲の合計を、Q 回答えてください。

- N ≤ 100、Q ≤ 2×10^5

## 考え方

**3次元の累積和**を作ります。`P[x][y][z]` = 「x 番目まで、y 番目まで、z 番目まで」の合計です。

直方体の合計は、2次元のときと同じように、**足したり引いたり**して求めます。それぞれの方向で「右はし」か「左はしの1つ前」を選び、「左はしの1つ前」を選んだ個数が奇数なら引き、偶数なら足します。全部で 8 個の項です。

numpy を使うと、表は3つの方向に `cumsum` をするだけで作れ、全部の質問もまとめて計算できます。

## 小さい例で確認

入力
```text
2
1 2 3 4
5 6 7 8
2
1 2 2 2 1 1
2 2 1 2 1 2
```

出力
```text
10
26
```

1つ目は、3 + 7 = 10 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
A = data[1:1 + N**3].reshape(N, N, N)
P = np.zeros((N + 1, N + 1, N + 1), dtype=np.int64)
P[1:, 1:, 1:] = A.cumsum(axis=0).cumsum(axis=1).cumsum(axis=2)
lx, rx, ly, ry, lz, rz = data[2 + N**3:].reshape(-1, 6).T
ans = 0
for x, sx in ((rx, 1), (lx - 1, -1)):
    for y, sy in ((ry, 1), (ly - 1, -1)):
        for z, sz in ((rz, 1), (lz - 1, -1)):
            ans = ans + sx * sy * sz * P[x, y, z]
print("\n".join(map(str, ans.tolist())))
```

計算量：O(N³ + Q)

## 間違えやすいところ

- 0 番目（合計が 0）の面を付けておくと、端の場合分けがいりません。

## 覚えておきたいこと

範囲の合計は、次元が増えても**累積和と、足し引き**（包除原理）で求まる。
