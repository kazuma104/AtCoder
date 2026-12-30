# ABC410 F - Balanced Rectangles

[問題ページ](https://atcoder.jp/contests/abc410/tasks/abc410_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：短い方の辺で2本の線を選び、累積和の同じ値を数える**

## 問題の要約

`#` と `.` のマス目について、`#` と `.` の個数が等しい長方形の個数を求めてください（H×W の合計は 3×10^5 以下）。

## 考え方

`#` を +1、`.` を −1 とすると、「合計が 0 の長方形」の個数です。

### 上下を決める

上の行 u と下の行 d を決めると、列ごとの合計が並んだ、1列の問題になります。左からの累積和で、**同じ値の組**の個数を数えればよいです。

### 計算の量

行の選び方は約 `H²/2`、1回が W なので、`H² W / 2` です。H と W の小さい方を H にすれば（必要なら縦横を入れかえる）、H ≤ √(3×10^5) ≒ 547 なので、約 8000万回で済みます。

累積和の値ごとの個数は、大きな配列に入れ、使った所だけを 0 にもどします。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
2 3
##.
.#.
```

出力
```text
6
```

横 1×2 が3個、縦 2×1、2×2、2×3 が1個ずつです。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    p = 1
    count = [0] * 600005
    base = 300002
    out = []
    for _ in range(int(data[0])):
        H, W = int(data[p]), int(data[p + 1])
        S = data[p + 2:p + 2 + H]
        p += 2 + H
        if H > W:  # 行の方を短くする
            S = ["".join(column) for column in zip(*S)]
            H, W = W, H
        A = [[1 if c == "#" else -1 for c in row] for row in S]
        ans = 0
        for u in range(H):
            column = [0] * W
            for d in range(u, H):
                row = A[d]
                count[base] = 1
                s = base
                for j in range(W):
                    x = column[j] + row[j]
                    column[j] = x
                    s += x
                    ans += count[s]
                    count[s] += 1
                s = base
                count[s] = 0
                for x in column:
                    s += x
                    count[s] = 0
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O(HW × min(H, W))

## 間違えやすいところ

- 個数の配列を毎回全部 0 にすると、間に合いません。

## 覚えておきたいこと

長方形の数え上げは、**短い方の辺で2本選んで**、残りは1列の累積和の問題にする。
