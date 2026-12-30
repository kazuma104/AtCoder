# ABC287 G - Balance Update Query

[問題ページ](https://atcoder.jp/contests/abc287/tasks/abc287_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：得点の順に並べた木で、大きい方から取る**

## 問題の要約

N 種類のカードがあり、得点 a_i と使える枚数 b_i が決まっています。「得点を変える」「枚数を変える」「x 枚選ぶときの得点の合計の最大値を答える（足りなければ −1）」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

x 枚選ぶなら、得点の**大きい方から**順に取ります。

### 先に全部の得点を集める

質問を全部読んでおけば、出てくる得点は多くても `N + Q` 種類です。大きい順に番号を付けておきます（座標圧縮）。

### BIT を2つ使う

得点の番号ごとに、「使える枚数の合計」と「得点 × 枚数の合計」を BIT で持ちます。

- 変更：古い分を引いて、新しい分を足す
- 質問：BIT の上を大きな飛び幅から進み、枚数が x を超えない所まで取る。残りの枚数は、次の得点のカードから取る

## 小さい例で確認

入力
```text
3
1 1
2 2
3 3
5
3 4
2 3 1
3 4
1 1 5
3 2
```

出力
```text
11
8
8
```

最初は 3 を3枚と 2 を1枚で 11 です。次は 3, 2, 2, 1 で 8、最後は 5, 3 で 8 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:1 + 2 * N:2]
    B = data[2:2 + 2 * N:2]
    pos = 1 + 2 * N
    queries = []
    scores = set(A)
    for _ in range(data[pos]):
        pos += 1
        if data[pos] == 3:
            queries.append((3, data[pos + 1], 0))
            pos += 1
        else:
            queries.append((data[pos], data[pos + 1] - 1, data[pos + 2]))
            if data[pos] == 1:
                scores.add(data[pos + 2])
            pos += 2
    score = [0] + sorted(scores, reverse=True)
    number = {a: i for i, a in enumerate(score) if i > 0}
    size = len(score) - 1
    count = [0] * (size + 1)
    total = [0] * (size + 1)
    everything = 0

    def add(a, b):  # 得点 a のカードを b 枚増やす
        nonlocal everything
        everything += b
        i = number[a]
        while i <= size:
            count[i] += b
            total[i] += a * b
            i += i & -i

    for a, b in zip(A, B):
        add(a, b)
    out = []
    top = 1 << size.bit_length()
    for t, x, y in queries:
        if t == 1:
            add(A[x], -B[x])
            A[x] = y
            add(y, B[x])
        elif t == 2:
            add(A[x], y - B[x])
            B[x] = y
        elif everything < x:
            out.append(-1)
        else:
            place = 0
            s = 0
            step = top
            while step:
                i = place + step
                if i <= size and count[i] <= x:
                    place = i
                    x -= count[i]
                    s += total[i]
                step >>= 1
            if x > 0:  # 残りは次の得点から
                s += x * score[place + 1]
            out.append(s)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log(N + Q))

## 間違えやすいところ

- 同じ得点のカードが何種類あっても、1つの番号にまとめてよいです。

## 覚えておきたいこと

「大きい方から x 個」が変わり続けるなら、**得点を番号にした BIT** の上を進む。
