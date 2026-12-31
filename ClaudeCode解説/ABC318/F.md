# ABC318 F - Octopus

[問題ページ](https://atcoder.jp/contests/abc318/tasks/abc318_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：条件が変わる場所だけを調べる**

## 問題の要約

数直線上に N 個の宝（座標 X_i）があります。頭を座標 k に置いたロボットの、長さ L_1 ≤ … ≤ L_N の N 本の足で、宝を1つずつ全部つかめるような整数 k の個数を求めてください。

- N ≤ 200、座標と長さは 10^18 まで

## 考え方

### k を決めたときの判定

宝までの距離を小さい順に並べ、`距離の i 番目 ≤ L_i` が全部成り立てば、全部つかめます（短い足には近い宝を割り当てる）。

### 調べる k をしぼる

k は多すぎるので、全部は試せません。判定の結果が変わるのは、「どれかの宝がどれかの足で届くかどうか」が変わるときだけです。宝 i に足 j が届くのは、`X_i − L_j ≤ k ≤ X_i + L_j` なので、変わる場所は、

- `X_i − L_j`（ここから届く）
- `X_i + L_j + 1`（ここから届かない）

だけです。全部で `2N²` = 8万か所です。

これらを小さい順に並べると、隣同士の間では結果は同じです。だから、それぞれの区間の**左端だけ**を調べ、つかめるなら区間の長さを足します。

8万 × 200 の並べ替えは、numpy でいくつかに分けて計算します。

## 小さい例で確認

入力
```text
3
-6 0 7
3 5 10
```

出力
```text
6
```

k が条件を満たす整数を数えます。

## コード

```python
import numpy as np

N = int(input())
X = np.array(input().split(), dtype=np.int64)
L = np.array(input().split(), dtype=np.int64)
points = np.unique(np.concatenate([
    (X[:, None] - L).ravel(),
    (X[:, None] + L + 1).ravel(),
]))
ok = []
for i in range(0, len(points), 10000):
    distance = np.sort(abs(points[i:i + 10000, None] - X), axis=1)
    ok += (distance <= L).all(axis=1).tolist()
points = points.tolist()
print(sum(points[i + 1] - points[i] for i in range(len(points) - 1) if ok[i]))
```

計算量：O(N³ log N)

## 間違えやすいところ

- 終わりの場所は `X_i + L_j + 1` です。+1 を忘れると、端を数え間違えます。

## 覚えておきたいこと

範囲がとても広いときは、**結果が変わる場所だけ**を調べて、間はまとめて数える。
