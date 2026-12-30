# ABC321 G - Electric Circuit

[問題ページ](https://atcoder.jp/contests/abc321/tasks/abc321_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：連結成分ごとに、できる確率を足す**

## 問題の要約

N 個の部品に、赤い端子と青い端子が合わせて M 個ずつ付いています。M 本のケーブルで、赤と青をランダムに1対1でつなぎます。できるグラフの、連結成分の個数の期待値を求めてください（mod 998244353）。

- N ≤ 17、M ≤ 10^5

## 考え方

### 期待値の分け方

連結成分の個数の期待値は、「部品の集合 S が、ちょうど1つの連結成分になる確率」を、全部の S について足したものです。

S の中の赤い端子の個数と青い端子の個数が同じ（c 個）でなければ、確率は 0 です。同じなら、S の中のつなぎ方のうち、全体がつながるものの数を `conn(S)` とすると、

```
確率 = conn(S) × (M − c)! ÷ M!
```

です（S の外は自由）。

### conn(S)

S の中のつなぎ方は、全部で `c!` 通りです。ここから、つながっていないものを引きます。S の一番小さい部品を含む連結成分を T とすると、

```
conn(S) = c! − Σ_{T ⊂ S, T ≠ S} conn(T) × （S − T の端子の個数）!
```

T は、S の一番小さい部品を含み、赤と青の個数が同じものだけです。

部分集合の部分集合を全部調べるので、`3^17 ÷ 3` = 約4300万回です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
2
1 2
3 2
```

出力
```text
499122178
```

2通りのつなぎ方で、連結成分は 1個と 2個です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    MOD = 998244353
    red = [0] * N
    blue = [0] * N
    for x in data[2:2 + M]:
        red[x - 1] += 1
    for x in data[2 + M:]:
        blue[x - 1] += 1
    fact = [1] * (M + 1)
    for i in range(1, M + 1):
        fact[i] = fact[i - 1] * i % MOD
    size = 1 << N
    count = [0] * size  # 赤の個数
    diff = [0] * size  # 赤の個数 - 青の個数
    for s in range(1, size):
        low = s & -s
        i = low.bit_length() - 1
        count[s] = count[s ^ low] + red[i]
        diff[s] = diff[s ^ low] + red[i] - blue[i]
    # 赤と青が同じときの c!（違うときは 0）
    free = [fact[count[s]] if diff[s] == 0 else 0 for s in range(size)]
    conn = [0] * size
    total = 0
    for s in range(1, size):
        if diff[s]:
            continue
        low = s & -s
        rest = s ^ low
        x = free[s]
        # out = S - T。rest の空でない部分集合
        out = rest
        while out:
            if free[out]:
                x -= conn[s ^ out] * free[out] % MOD
            out = (out - 1) & rest
        conn[s] = x % MOD
        total += conn[s] * fact[M - count[s]] % MOD
    print(total % MOD * pow(fact[M], MOD - 2, MOD) % MOD)


main()
```

計算量：O(3^N)

## 間違えやすいところ

- 端子の1つもない部品は、それだけで1つの連結成分です（0! = 1 として正しく計算される）。

## 覚えておきたいこと

連結成分の個数の期待値は、**「この集合が1つの成分になる確率」の合計**。連結なものは、全部から引いて数える。
