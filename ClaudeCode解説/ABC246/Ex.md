# ABC246 Ex - 01? Queries

[問題ページ](https://atcoder.jp/contests/abc246/tasks/abc246_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3×3の行列をセグメント木に**

## 問題の要約

0, 1, ? の文字列 S の1文字を変えるたびに、「? を 0 か 1 にして作れる文字列の部分列」として、あり得る空でない文字列の数を答えてください（998244353 で割った余り）。

- N, Q ≤ 10^5

## 考え方

### 種類を数える DP

前から見ていき、

- `x` = 0 で終わる部分列の種類
- `y` = 1 で終わる部分列の種類

とします。文字が 0 のとき、0 で終わるものは「今までの全部（空も含む）の後ろに 0 を付けたもの」になります。

```
文字 0：x = x + y + 1
文字 1：y = x + y + 1
文字 ?：x も y も、x + y + 1（変える前の値で計算）
```

### 行列にする

(x, y, 1) に**3×3の行列**を掛ける形で書けます。例えば文字 0 は、`x' = 1x + 1y + 1`、`y' = 0x + 1y + 0` です。

行列の積を**セグメント木**で持てば、1文字の変更は log N 回の掛け算で済みます。最後の行はいつも (0, 0, 1) なので、上の6個の数だけを持ちます。

最初は x = y = 0 なので、答えは、全体の積の「定数の部分」2つの合計です。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 2
01
1 1
2 ?
```

出力
```text
2
4
```

"11" は 1, 11 の2種類、"1?" は 0, 1, 10, 11 の4種類です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N, Q = int(data[0]), int(data[1])
    S = data[2]
    MOD = 998244353
    # 行列の上の 2 行 (a b c / d e f)
    table = {
        "0": (1, 1, 1, 0, 1, 0),
        "1": (1, 0, 0, 1, 1, 1),
        "?": (1, 1, 1, 1, 1, 1),
    }
    SIZE = 1
    while SIZE < N:
        SIZE *= 2
    tree = [(1, 0, 0, 0, 1, 0)] * (2 * SIZE)  # 何もしない行列
    for i, ch in enumerate(S):
        tree[SIZE + i] = table[ch]

    def combine(p, q):  # p の後に q を行う（行列の積 q × p）
        a, b, c, d, e, f = p
        g, h, i, j, k, l = q
        return ((g * a + h * d) % MOD, (g * b + h * e) % MOD, (g * c + h * f + i) % MOD,
                (j * a + k * d) % MOD, (j * b + k * e) % MOD, (j * c + k * f + l) % MOD)

    for i in range(SIZE - 1, 0, -1):
        tree[i] = combine(tree[2 * i], tree[2 * i + 1])
    out = []
    for t in range(Q):
        i = SIZE + int(data[3 + 2 * t]) - 1
        tree[i] = table[data[4 + 2 * t]]
        i >>= 1
        while i:
            tree[i] = combine(tree[2 * i], tree[2 * i + 1])
            i >>= 1
        out.append((tree[1][2] + tree[1][5]) % MOD)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 行列の掛ける順番に注意します。後の文字の行列を左から掛けます。

## 覚えておきたいこと

「1か所の変更ごとに DP の答え」は、**DP を行列にしてセグメント木**。
