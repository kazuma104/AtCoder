# ABC244 Ex - Linear Maximization

[問題ページ](https://atcoder.jp/contests/abc244/tasks/abc244_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：向きを並べて Li Chao Tree**

## 問題の要約

点 (X, Y) を1つ加えるたびに、方向 (A, B) について、今までの点の `A×x + B×y` の最大値を答えてください。

- Q ≤ 2×10^5、値の大きさ ≤ 10^9

## 考え方

### 向きの順に並べる

全部の質問の方向 (A, B) を先に読んで、**角度の順**に並べます。上半分（B > 0 など）と下半分に分け、下半分は点も方向もマイナスにして、上半分として考えます。

2つの点 p, q をくらべると、上半分の中では、「どちらの値が大きいか」が**多くても1回しか入れかわりません**（直線同士のくらべ方と同じ）。

### Li Chao Tree

この性質があるとき、**Li Chao Tree** という木が使えます。角度の順に並んだ質問の上に木を作り、それぞれの場所に点を1つだけ置きます。

点 p を加えるとき、範囲の**真ん中**で今の点とくらべ、

1. 勝った方をその場所に残す
2. 負けた方がまだ勝てる可能性があるのは、左半分か右半分の片方だけなので、そちらへ進む

質問のときは、根からその場所まで下りながら、出てきた点の値の最大をとります。加えるのも質問も O(log Q) です。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
1 0 1 1
0 2 -1 3
```

出力
```text
1
6
```

2つ目は、(1,0) なら −1、(0,2) なら 6 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q = data[0]
    X, Y, A, B = data[1::4], data[2::4], data[3::4], data[4::4]
    answer = [0] * Q
    BIG = 1 << 62

    # sign = 1：上半分の方向、-1：下半分の方向（全部マイナスにして考える）
    for sign in (1, -1):
        queries = []
        for i in range(Q):
            a, b = A[i] * sign, B[i] * sign
            if b > 0:
                queries.append((a * BIG // b, i))  # a/b の順に並べる
            elif b == 0 and a > 0:
                queries.append((BIG * BIG, i))  # 真横は最後
        if not queries:
            continue
        queries.sort()
        place = [-1] * Q
        SIZE = 1
        while SIZE < len(queries):
            SIZE *= 2
        qa = []
        qb = []
        for k in range(SIZE):
            i = queries[min(k, len(queries) - 1)][1]
            qa.append(A[i] * sign)
            qb.append(B[i] * sign)
        for k, (_, i) in enumerate(queries):
            place[i] = k

        px = [0] * (2 * SIZE)  # それぞれの場所に置いた点
        py = [0] * (2 * SIZE)
        have = [False] * (2 * SIZE)
        for i in range(Q):
            x, y = X[i] * sign, Y[i] * sign
            node, l, r = 1, 0, SIZE
            while True:
                if not have[node]:
                    have[node] = True
                    px[node], py[node] = x, y
                    break
                m = (l + r) // 2
                # 真ん中で勝った方を残す
                if qa[m] * x + qb[m] * y > qa[m] * px[node] + qb[m] * py[node]:
                    x, px[node] = px[node], x
                    y, py[node] = py[node], y
                if r - l == 1:
                    break
                # 負けた方が左端で勝つなら左へ、そうでなければ右へ
                if qa[l] * x + qb[l] * y > qa[l] * px[node] + qb[l] * py[node]:
                    node, r = 2 * node, m
                else:
                    node, l = 2 * node + 1, m
            if place[i] >= 0:
                a, b = A[i] * sign, B[i] * sign
                best = -BIG
                node = SIZE + place[i]
                while node > 0:
                    if have[node]:
                        value = a * px[node] + b * py[node]
                        if value > best:
                            best = value
                    node >>= 1
                answer[i] = best
    print("\n".join(map(str, answer)))


main()
```

計算量：O(Q log Q)

## 間違えやすいところ

- 角度を小数でくらべると、誤差で順番を間違えることがあります。大きな整数を掛けてから割ります。
- (A, B) = (0, 0) のときの答えは 0 です。

## 覚えておきたいこと

「2つをくらべた勝ち負けが1回しか入れかわらない」なら、**Li Chao Tree** で最大値を求められる。
