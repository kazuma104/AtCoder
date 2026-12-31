# ABC421 F - Erase between X and Y

[問題ページ](https://atcoder.jp/contests/abc421/tasks/abc421_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両方の向きに、同時に探す**

## 問題の要約

最初は数列 (0) です。i 回目に、「x の直後に i を入れる」か、「x と y の間の数の合計を答えて、それらを消す」を行います。Q 回処理してください。

- Q ≤ 5×10^5

## 考え方

数の前後のつながりだけを持つ、**連結リスト**を使います。`next[x]` = x の次の数です。入れるのは O(1) です。

### 間を消す

x と y のどちらが前にあるかが分からないのが問題です。x から後ろへ、間違って進むと、最後まで行ってしまうかもしれません。

そこで、「x から後ろへ進む」ことと「y から後ろへ進む」ことを、**1歩ずつ同時に**行います。どちらかが相手に着いたら終わりです。進む歩数は、間の個数の2倍くらいで済みます。

間の数はその後消えるので、進む歩数の合計は O(Q) です。

## 小さい例で確認

入力
```text
6
1 0
1 1
1 0
2 0 1
1 0
2 2 5
```

出力
```text
3
1
```

(0, 3, 1, 2) から 3 を消し、(0, 5, 1, 2) から 1 を消します。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q = data[0]
    after = [-1] * (Q + 2)  # after[-1] は、いつも -1
    out = []
    p = 1
    for i in range(1, Q + 1):
        if data[p] == 1:
            x = data[p + 1]
            p += 2
            after[i] = after[x]
            after[x] = i
        else:
            x, y = data[p + 1], data[p + 2]
            p += 3
            a, b = after[x], after[y]
            s = t = 0
            while True:
                if a == y:  # x が前
                    out.append(s)
                    after[x] = y
                    break
                if b == x:  # y が前
                    out.append(t)
                    after[y] = x
                    break
                if a >= 0:
                    s += a
                    a = after[a]
                if b >= 0:
                    t += b
                    b = after[b]
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q)

## 間違えやすいところ

- 片方の向きだけを先に探すと、毎回最後まで行って、間に合わないことがあります。

## 覚えておきたいこと

どちらに進むか分からないときは、**両方を同時に1歩ずつ**。消えるものだけを見れば、合計は少ない。
