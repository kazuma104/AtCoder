# ABC276 Ex - Construct a Matrix

[問題ページ](https://atcoder.jp/contests/abc276/tasks/abc276_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0になる条件と、1か2かの条件を分ける**

## 問題の要約

N×N の行列（値は 0, 1, 2）で、Q 個の「長方形の範囲の積を3で割った余りが e_i」という条件を全部満たすものを1つ作ってください（なければ No）。

- N, Q ≤ 2000

## 考え方

### 0 かどうか

- e = 1, 2 → 範囲の中に 0 は**1つもない**
- e = 0 → 範囲の中に 0 が**1つ以上ある**

だから、e ≠ 0 の範囲に入っていないマスは、**全部 0 にする**のが一番良いです。その後、e = 0 の範囲に 0 があるかを、二次元の累積和で確認します。

### 1 か 2 か

e ≠ 0 の範囲では、`2 × 2 = 4 → 余り 1` なので、積は「2 の個数が偶数なら 1、奇数なら 2」です。1 を 0、2 を 1 と思えば、**XOR** の条件になります。

二次元の累積 XOR を X とすると、1つの条件は、4つの角の

```
X(b, d) ^ X(a−1, d) ^ X(b, c−1) ^ X(a−1, c−1) = (e = 2 なら 1)
```

という式になります。出てくる角は多くても `4Q` = 8000個なので、これは「0 か 1 の変数の連立方程式」です。**掃き出し法**で解きます。式を Python の大きな整数（1ビットが1変数）で表せば、XOR 1回で1行分の計算ができて、とても速いです。

解けたら、決まらなかった X は全部 0 にして、X からマスの値を元にもどします。

## 小さい例で確認

入力
```text
2 3
1 1 1 2 0
1 2 1 1 2
2 2 1 2 1
```

出力
```text
Yes
2 0
1 1
```

2つ目と3つ目の範囲に入らないのは、右上だけです。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    queries = [data[2 + 5 * i:7 + 5 * i] for i in range(Q)]

    # 0 にしてはいけないマス（いもす法）
    cover = np.zeros((N + 2, N + 2), dtype=np.int64)
    number = {}  # 角 (i, j) → 変数の番号（0 番のビットは右辺）
    rows = {}  # 一番上のビット → 式
    ok = True
    for a, b, c, d, e in queries:
        if e == 0:
            continue
        cover[a, c] += 1
        cover[a, d + 1] -= 1
        cover[b + 1, c] -= 1
        cover[b + 1, d + 1] += 1
        row = e - 1
        for corner in ((b, d), (a - 1, d), (b, c - 1), (a - 1, c - 1)):
            if corner not in number:
                number[corner] = len(number) + 1
            row ^= 1 << number[corner]
        while row > 1:  # 掃き出し法
            top = row.bit_length() - 1
            if top not in rows:
                rows[top] = row
                break
            row ^= rows[top]
        if row == 1:  # 0 = 1 になった
            ok = False
    must = np.cumsum(np.cumsum(cover, axis=0), axis=1)[1:N + 1, 1:N + 1] > 0
    zeros = np.zeros((N + 1, N + 1), dtype=np.int64)
    zeros[1:, 1:] = np.cumsum(np.cumsum(~must, axis=0), axis=1)
    for a, b, c, d, e in queries:
        if e == 0 and zeros[b, d] - zeros[a - 1, d] - zeros[b, c - 1] + zeros[a - 1, c - 1] == 0:
            ok = False
    if not ok:
        print("No")
        return

    # 下のビットの変数から順に値を決める
    solution = 1  # 右辺のビットを 1 にしておく
    for top in sorted(rows):
        if bin(rows[top] & solution).count("1") % 2:
            solution |= 1 << top
    X = np.zeros((N + 1, N + 1), dtype=np.int64)
    for (i, j), k in number.items():
        X[i, j] = solution >> k & 1
    cell = X[1:, 1:] ^ X[:-1, 1:] ^ X[1:, :-1] ^ X[:-1, :-1]
    answer = np.where(must, cell + 1, 0)
    print("Yes")
    print("\n".join(" ".join(map(str, row)) for row in answer.tolist()))


main()
```

計算量：O(N² + Q³ ÷ 64)

## 間違えやすいところ

- 0 のマスの「1 か 2 か」は関係ないので、X からもどした値を捨てて 0 にします。

## 覚えておきたいこと

余り 3 の積は、「**0 があるか**」と「**2 の個数の偶奇**」に分ける。偶奇の条件は XOR の連立方程式。
