# ABC379 G - Count Grid 3-coloring

[問題ページ](https://atcoder.jp/contests/abc379/tasks/abc379_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：短い方の幅の、色の並びを状態にする**

## 問題の要約

H×W のマスに 1, 2, 3 か `?` が書いてあります。`?` を 1〜3 に変えて、隣り合うマスの数字が全部違うようにする方法は何通りですか（998244353 で割った余り）。

- H×W ≤ 200

## 考え方

H×W ≤ 200 なので、短い方は 14 以下です。必要なら縦横を入れかえて、横幅 W を 14 以下にします。

### 1マスずつ決める

左上から順に、1マスずつ数字を決めていきます。覚えておくのは、**一番最近に決めた W マス**の数字です（境界線の DP）。新しいマスは、上のマス（W 個前）と、左のマス（1個前）と違う数字にします。

### 状態の数

W マスの並びは `3^14` = 478万通りありますが、隣同士が違うものだけなら、とても少なくなります。c 列目まで新しい行を決めたとき、左の c マスと右の W − c マスは、それぞれの中で隣同士が違うので、

```
3 × 2^{c−1} × 3 × 2^{W−c−1} = 9 × 2^{W−2} ≒ 3万7千通り
```

です。

### numpy でまとめて計算

列 c ごとに、「上のマスの数字が o の状態」から「新しい数字を k にした状態」への番号の対応表を、先に作っておきます（o ≠ k の 6 通り）。あとは、マスごとに、対応表を使って足すだけです。

## 小さい例で確認

入力
```text
2 2
1?
?3
```

出力
```text
1
```

? はどちらも 2 しかありません。

## コード

```python
import numpy as np

MOD = 998244353


def main():
    H, W = map(int, input().split())
    S = [input() for _ in range(H)]
    if W > H:
        S = ["".join(row) for row in zip(*S)]
        H, W = W, H
    # part[n]: 隣同士が違う、長さ n の並び（3 進数、最初の文字が一番下の桁）
    part = [np.zeros(1, dtype=np.int64)]
    if W >= 1:
        part.append(np.arange(3, dtype=np.int64))
    for n in range(2, W + 1):
        old = part[-1]
        last = old // 3 ** (n - 2)
        part.append(np.concatenate([old[last != k] + k * 3 ** (n - 1) for k in range(3)]))
    # codes[c]: 左の c マスが新しい行、残りが上の行
    codes = []
    for c in range(W + 1):
        code = (part[c][:, None] + part[W - c][None, :] * 3**c).ravel()
        codes.append(np.sort(code))
    moves = []  # moves[c][k] = (元の番号, 先の番号) の一覧
    for c in range(W):
        code = codes[c]
        above = code // 3**c % 3
        left = code // 3 ** (c - 1) % 3 if c > 0 else np.full(len(code), -1)
        table = []
        for k in range(3):
            pairs = []
            for o in range(3):
                if o != k:
                    source = np.flatnonzero((above == o) & (left != k))
                    target = np.searchsorted(codes[c + 1], code[source] + (k - o) * 3**c)
                    pairs.append((source, target))
            table.append(pairs)
        moves.append(table)
    # 1 行目
    code = codes[0]
    dp = np.ones(len(code), dtype=np.int64)
    for j, s in enumerate(S[0]):
        if s != "?":
            dp[code // 3**j % 3 != int(s) - 1] = 0
    for i in range(1, H):
        for j in range(W):
            new = np.zeros(len(codes[j + 1]), dtype=np.int64)
            for k in range(3):
                if S[i][j] in ("?", str(k + 1)):
                    for source, target in moves[j][k]:
                        new[target] += dp[source]
            dp = new % MOD
    print(int(dp.sum()) % MOD)


main()
```

計算量：O(HW × 2^{min(H, W)})

## 間違えやすいところ

- 横幅が大きいままだと、状態が多すぎます。必ず短い方を幅にします。

## 覚えておきたいこと

マス目の塗り分けは、**短い方の幅だけの並びを覚えて、1マスずつ**進める。
