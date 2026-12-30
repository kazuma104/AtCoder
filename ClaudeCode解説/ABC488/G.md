# ABC488 G - Simple Math ?

[問題ページ](https://atcoder.jp/contests/abc488/tasks/abc488_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：たてと横を入れかえて、直線の下の点を数える**

## 問題の要約

`Σ_{i=1}^{N} ⌊ √A × i ⌋` を 998244353 で割った余りを求めてください（テストケースは T 個）。

- T ≤ 2×10^5、N, A ≤ 10^9

## 考え方

### 直線の下の点の個数

`α = √A` とします。求めるのは、直線 y = αx の下にある、整数の点（1 ≤ x ≤ N、y ≥ 1）の個数です。

- **α ≥ 1**：整数の部分 k を取り出す。`k × N(N+1)/2` を足し、α から k を引く
- **α < 1**：`m = ⌊Nα⌋` とし、**たてと横を入れかえる**。長方形の全部の点 `N × m` から、直線の反対側の点を引く。反対側は、傾き `1/α` の直線で、x が 1〜m の問題と同じ（無理数なので、直線の上に点はない）

この 2 つを交互にくり返すと、N はどんどん小さくなり、40 回くらいで終わります（ユークリッドの互除法と同じ）。

### α の形

α は、いつも `(√A + P) ÷ Q`（P, Q は整数）の形で書けます。k を引いて逆数にすると、

```
P' = k Q − P
Q' = (A − P'²) ÷ Q
```

となり、Q' は必ず整数です（連分数の計算）。

### 正確に切り捨てる

`⌊N√A⌋` は、小数で計算した値から、±1 のずれを直します。`N²A − r²` は 10^27 くらいの数同士の引き算ですが、差は小さいので、64 ビットの**あふれを気にせず**計算すれば、正しい差になります。

A が平方数なら、最初の k だけで終わりです。

T が大きいので、numpy で、全部のテストケースをまとめて進めます。

## 小さい例で確認

入力
```text
2
3 2
2 4
```

出力
```text
7
6
```

1つ目は 1 + 2 + 4 = 7、2つ目は 2 + 4 = 6 です。

## コード

```python
import sys
import numpy as np

MOD = 998244353


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    T = int(data[0])
    N, A = data[1::2].copy(), data[2::2].copy()
    ans = np.zeros(T, dtype=np.int64)
    who = np.arange(T)
    root = np.sqrt(A.astype(np.float64))
    floor_root = root.astype(np.int64)  # A <= 10^9 なので、切り捨ても正確
    P = np.zeros(T, dtype=np.int64)
    Q = np.ones(T, dtype=np.int64)
    sign = 1
    while len(who):
        # 整数の部分を取り出す
        k = (floor_root + P) // Q
        add = N * (N + 1) // 2 % MOD * k % MOD
        P = k * Q - P
        next_q = (A - P * P) // Q
        # r = floor(N √A)
        r = (N * root).astype(np.int64)
        gap = N * N * A - r * r  # あふれても、差は正しい
        r -= gap < 0
        gap = N * N * A - r * r
        r += gap >= 2 * r + 1
        m = (r - N * P) // Q  # floor(N α)
        add += N % MOD * (m % MOD) % MOD
        ans[who] += sign * add
        keep = (next_q > 0) & (m > 0)
        who, A, root, floor_root, P = who[keep], A[keep], root[keep], floor_root[keep], P[keep]
        N, Q = m[keep], next_q[keep]
        sign = -sign
    print("\n".join(map(str, (ans % MOD).tolist())))


main()
```

計算量：O(T log N)

## 間違えやすいところ

- `√A × i` を小数で計算すると、大きい i で切り捨てを間違えます。

## 覚えておきたいこと

`⌊αi⌋` の合計は、**整数部分を引く → たてと横を入れかえる**のくり返し。√ が入っても、連分数の形で正確に計算できる。
