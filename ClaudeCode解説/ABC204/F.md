# ABC204 F - Hanjo 2

[問題ページ](https://atcoder.jp/contests/abc204/tasks/abc204_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：列の状態を行列の累乗で**

## 問題の要約

H×W の部屋に、2×1 の畳と 1×1 の半畳を敷き詰めます。何通りありますか（998244353 で割った余り）。

- H ≤ 6、W ≤ 10^12

## 考え方

### 列ごとに考える

左の列から順に埋めていきます。横向きの畳は、次の列にはみ出します。だから、「次の列の、**もう埋まっているマスの集合**」だけを覚えれば十分です。縦は6マスなので、状態は `2^6 = 64` 個です。

### 1列進む

状態 a（埋まっているマス）の列を、上から順に埋めます。

- 埋まっている → 次のマスへ
- 半畳を置く
- 縦の畳を置く（下のマスも空いているとき）
- 横の畳を置く → 次の列のそのマスが埋まる

こうして、状態 a → 状態 b の場合の数を、64×64 の**行列**にします。

### W 列進む

W はとても大きいので、行列の W 乗を**繰り返し2乗法**で計算します。最後に、はみ出しがない状態（0 → 0）の値が答えです。

## 小さい例で確認

入力
```text
2 2
```

出力
```text
7
```

畳0枚が1通り、1枚が4通り、2枚が2通りです。

## コード

```python
import numpy as np

H, W = map(int, input().split())
MOD = 998244353
SIZE = 1 << H
T = np.zeros((SIZE, SIZE), dtype=np.int64)


def fill(start, used, row, after):
    # row 行目から下を埋める。after は次の列の埋まるマス
    if row == H:
        T[after, start] += 1
        return
    if used >> row & 1:
        fill(start, used, row + 1, after)
        return
    fill(start, used, row + 1, after)  # 半畳
    fill(start, used, row + 1, after | 1 << row)  # 横の畳
    if row + 1 < H and not used >> (row + 1) & 1:  # 縦の畳
        fill(start, used, row + 2, after)


for s in range(SIZE):
    fill(s, s, 0, 0)


def multiply(X, Y):
    # あふれないように、上と下に分けて掛ける
    return ((X >> 15) @ Y % MOD * 32768 + (X & 32767) @ Y) % MOD


v = np.zeros((SIZE, 1), dtype=np.int64)
v[0] = 1
while W > 0:
    if W % 2 == 1:
        v = multiply(T, v)
    T = multiply(T, T)
    W //= 2
print(int(v[0, 0]))
```

計算量：O(8^H × log W)

## 間違えやすいところ

- 最後の列からはみ出す敷き方は数えないので、状態 0 だけを答えます。

## 覚えておきたいこと

細長いマス目の敷き詰めは、**列の境目の状態**と行列の累乗。
