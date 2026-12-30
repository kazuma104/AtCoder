# ABC375 C - Spiral Rotation

[問題ページ](https://atcoder.jp/contests/abc375/tasks/abc375_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：マスごとに、何回まわるかを数える**

## 問題の要約

N×N（N は偶数）の白黒のマス目があります。i = 1, 2, …, N/2 の順に、「外から i 番目の枠より内側の部分全体を、右に 90 度回す」を行った後の色を答えてください。

- N ≤ 3000

## 考え方

外から d 番目の枠にあるマスは、i = 1, 2, …, d の操作で回されるので、ちょうど **d 回**まわります。中心は変わらないので、回っても同じ枠の中にいます。

4回まわると元にもどるので、`d mod 4` 回だけ回した結果を使えばよいです。

そこで、全体を 0, 1, 2, 3 回まわした4枚の表を作り、マスごとに、枠の番号に合った表から色を取ります。

numpy の `np.rot90(A, -1)` が、右に 90 度回す計算です。枠の番号は、4つの辺までの距離の最小です。

## 小さい例で確認

入力
```text
4
#...
....
....
....
```

出力
```text
...#
....
....
....
```

左上のすみは1番目の枠なので、1回だけまわって、右上に行きます。

## コード

```python
import sys
import numpy as np

lines = sys.stdin.read().split()
N = int(lines[0])
A = np.array([list(s.encode()) for s in lines[1:]], dtype=np.uint8)
i = np.arange(N)
side = np.minimum(i, N - 1 - i) + 1
ring = np.minimum(side[:, None], side[None, :]) % 4  # 何回まわるか
B = A.copy()
for k in range(1, 4):
    B = np.where(ring == k, np.rot90(A, -k), B)
print("\n".join(row.tobytes().decode() for row in B))
```

計算量：O(N²)

## 間違えやすいところ

- 書いてある操作をそのまま行うと、O(N³) になります。

## 覚えておきたいこと

「内側だけをくり返し回す」なら、**マスごとに、何回まわるか**を考える。
