# ABC477 F - Count Cells in a Window

[問題ページ](https://atcoder.jp/contests/abc477/tasks/abc477_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行の先頭からの個数の差にして、1次式を BIT で足す**

## 問題の要約

N 行 M 列のマス目の、行 i では、列 L_i〜R_i が黒です。Q 個の質問ごとに、行 A〜B、列 C〜D の長方形の中の、黒いマスの個数を答えてください。

- N, M, Q ≤ 2×10^5

## 考え方

### 引き算に分ける

「行 1〜i、列 1〜x の黒の個数」を F(i, x) とすると、答えは

```
F(B, D) − F(B, C−1) − F(A−1, D) + F(A−1, C−1)
```

です（2次元の累積和と同じ）。

### F(i, x) を求める

1つの行で、列 x までにある黒の個数は、

- x < L：0
- L ≤ x < R：`x − L + 1`
- x ≥ R：`R − L + 1`

これは、「L 以上で `x + (1 − L)` を足す」「R 以上で `−x + R` を足す」ことと同じです。どちらも x の**1次式**です。

行を上から順に加えながら、列を場所とする **BIT** に、「x の係数」と「定数」を足していきます。質問は、行 A − 1 と B を加え終わった時点で答えます。

係数と定数を1つの整数にまとめると、BIT は1つで済みます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 5 2
1 3
2 5
4 4
1 3 3 4
2 2 1 2
```

出力
```text
4
1
```

列 3〜4 の黒は、行ごとに 1, 2, 1 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[0], data[1], data[2]
    p = 3 + 2 * N
    ask = [[] for _ in range(N + 1)]  # 行ごとに答える質問（+ と -）
    for q in range(Q):
        a, b = data[p + 4 * q], data[p + 4 * q + 1]
        ask[a - 1].append(2 * q)
        ask[b].append(2 * q + 1)
    bit = [0] * (M + 1)
    SHIFT = 40  # （係数）× 2^40 + （定数）
    HALF = 1 << 39
    ans = [0] * Q
    for i in range(1, N + 1):
        l, r = data[2 * i + 1], data[2 * i + 2]
        w = (1 << SHIFT) + 1 - l
        while l <= M:
            bit[l] += w
            l += l & -l
        w = r - (1 << SHIFT)
        while r <= M:
            bit[r] += w
            r += r & -r
        for z in ask[i]:
            q = z >> 1
            c, d = data[p + 4 * q + 2] - 1, data[p + 4 * q + 3]
            x, s = d, 0
            while x:
                s += bit[x]
                x &= x - 1
            k = (s + HALF) >> SHIFT
            total = k * d + s - (k << SHIFT)
            x, s = c, 0
            while x:
                s += bit[x]
                x &= x - 1
            k = (s + HALF) >> SHIFT
            total -= k * c + s - (k << SHIFT)
            ans[q] += total if z & 1 else -total
    print("\n".join(map(str, ans)))


main()
```

計算量：O((N + Q) log M)

## 間違えやすいところ

- 定数はマイナスになることがあるので、係数を取り出すときに、半分を足してから割ります。

## 覚えておきたいこと

「x までの個数」が折れ線なら、**1次式の係数を BIT に足す**。
