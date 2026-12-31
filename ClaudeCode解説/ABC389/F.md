# ABC389 F - Rated Range

[問題ページ](https://atcoder.jp/contests/abc389/tasks/abc389_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順番が変わらないので、範囲で 1 を足す**

## 問題の要約

N 回のコンテストがあり、i 回目は、レーティングが L_i 以上 R_i 以下なら 1 増えます。最初のレーティングが X のときの最後のレーティングを、Q 個の X について答えてください。

- N ≤ 2×10^5、値 ≤ 5×10^5

## 考え方

全部の最初の値 X = 1, 2, …, 5×10^5 の、今の値を同時に持ちます。

大事なのは、**順番が入れかわらない**ことです。小さい方が大きい方に追いつくことはあっても、追いこすことはありません。だから、今の値を X の順に並べた列は、いつも小さい順になっています。

1回のコンテストで 1 増えるのは、今の値が L 以上 R 以下のものなので、列の中の**連続した範囲**です。

- 隣同士の差を **BIT** で持つ（最初は全部 1）。範囲に 1 を足すのは、始まりの差を +1、終わりの次の差を −1 するだけ
- 「値が L 以上の最初の場所」は、BIT の上を**大きい区間から順に進む**と、1回の O(log) で見つかる

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
1 5
1 3
3 6
3
3
5
8
```

出力
```text
5
7
8
```

X = 3 は 4 → 4 → 5、X = 5 は 6 → 6 → 7 と変わります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    SIZE = 1 << 19  # 5 * 10^5 より大きい 2 の累乗
    bit = [0] * (SIZE + 1)
    for i in range(1, SIZE + 1):  # 差が全部 1 の BIT
        bit[i] = i & -i

    def find(x):  # 値が x 以上となる最初の場所
        p = 0
        w = SIZE
        while w:
            q = p + w
            if q <= SIZE and bit[q] < x:
                x -= bit[q]
                p = q
            w >>= 1
        return p + 1

    for i in range(1, 2 * N + 1, 2):
        l, r = find(data[i]), find(data[i + 1] + 1)
        while l <= SIZE:
            bit[l] += 1
            l += l & -l
        while r <= SIZE:
            bit[r] -= 1
            r += r & -r
    out = []
    for x in data[2 * N + 2:]:
        s = 0
        while x:
            s += bit[x]
            x &= x - 1
        out.append(s)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log(値の最大))

## 間違えやすいところ

- 今の値が L 以上 R 以下かどうかは、最初の値ではなく、その時点の値で決まります。

## 覚えておきたいこと

全部の初期値を同時に動かす問題は、**大小の順番が変わらない**ことを使う。
