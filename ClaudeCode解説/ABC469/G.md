# ABC469 G - K-nacci Operations

[問題ページ](https://atcoder.jp/contests/abc469/tasks/abc469_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：操作の列は「ずらし + 反転」。向きの周期を使う**

## 問題の要約

a, b の文字列 S_1, …, S_K があり、i > K では `S_i = S_{i−1} S_{i−2} … S_{i−K}`（順につなげる）です。文字列 T に、S_N の文字の順に、「a：先頭の文字を末尾へ移す」「b：全体を反転する」を行った結果を求めてください。

- K ≤ 100、N ≤ 10^18、|T| ≤ 2×10^5

## 考え方

### 操作の列を2つの数で表す

どんな操作の列でも、結果は「p 文字目が、もとの `(ε p + s) mod |T|` 文字目」と書けます（ε は 1 か −1）。

- a：`s += ε`
- b：`s −= ε`、`ε = −ε`

列 X の後に Y を行うと、`ε = ε_X ε_Y`、`s = s_X + ε_X s_Y` です。

だから、S_i の s は、前の K 個の s に、1 か −1 を掛けて足したものです。

### 向きの周期

S_i の反転の回数の偶奇を考えると、`S_{i+1}` は、「S_i と、S_i から最後の `S_{i−K}` を取り除いたもの」をつなげたものです。S_i が 2 回分で打ち消し合うので、`ε_{i+1} = ε_{i−K}`。つまり、ε は **周期 K + 1** でくり返します。

### 行列

「s の K 個の組」を1つ進める式の係数は、周期 K + 1 で同じものがくり返されます。K + 1 回分をまとめて1つの K×K の行列にし、`（N − K） ÷ (K + 1)` 乗します。残りは1つずつ進めます。行列の掛け算は、|T| で割った余りで行います。

## 小さい例で確認

入力
```text
2
a
b
3
abcd
```

出力
```text
cbad
```

S_3 = "ba" です。反転して dcba、先頭を末尾へ移して cbad です。

## コード

```python
import sys
import numpy as np


def main():
    data = sys.stdin.read().split()
    K = int(data[0])
    N = int(data[K + 1])
    T = data[K + 2]
    L = len(T)
    eps, shift = [], []
    for w in data[1:K + 1]:
        e, s = 1, 0
        for c in w:
            if c == "a":
                s += e
            else:
                s -= e
                e = -e
        eps.append(e)
        shift.append(s % L)
    e = 1
    for x in eps:
        e *= x
    eps.append(e)  # 番号 0 〜 K が 1 周期

    def coefficients(i):  # S_i（番号は 0 から）を作るときの、前の K 個の係数
        row = []
        e = 1
        for j in range(1, K + 1):
            row.append(e)
            e *= eps[(i - j) % (K + 1)]
        return np.array(row, dtype=np.float64)

    def times(A, B):
        return (A @ B) % L

    if N <= K:
        e, s = eps[N - 1], shift[N - 1]
    else:
        q, r = divmod(N - K, K + 1)
        # 1 周期分の行列。M の行 j は、「j 個前の s」を最初の組で表したもの
        M = np.eye(K)
        for i in range(K, 2 * K + 1):
            row = (coefficients(i) @ M) % L
            M = np.concatenate((row[None, :], M[:-1]))
        v = np.array(shift[::-1], dtype=np.float64)  # 1 つ前、2 つ前、…
        while q:
            if q & 1:
                v = times(M, v)
            M = times(M, M)
            q >>= 1
        for i in range(K, K + r):
            v = np.concatenate(([coefficients(i) @ v % L], v[:-1]))
        e, s = eps[(N - 1) % (K + 1)], int(v[0])
    print("".join([T[(e * p + s) % L] for p in range(L)]))


main()
```

計算量：O(文字数の合計 + K³ log N + |T|)

## 間違えやすいところ

- つなげる順は、新しいもの（S_{i−1}）が先です。

## 覚えておきたいこと

「ずらす・反転する」の列は、**向きと、ずれの2つの数**だけ。向きに周期があれば、行列のべき乗が使える。
