# ABC459 C - Drop Blocks

[問題ページ](https://atcoder.jp/contests/abc459/tasks/abc459_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：高さが h 以上のマスの個数を持つ**

## 問題の要約

N 個のマスに、「マス x にブロックを1つ積み、全部のマスに1つ以上あれば、全部から1つずつ取り除く」「ブロックが y 個以上のマスの個数を答える」を Q 回行ってください。

- N, Q ≤ 3×10^5

## 考え方

取り除くのを本当に行うと、1回に N かかります。そこで、ブロックは**取り除かず**に、「今までに取り除いた回数」 r だけを覚えます。マスの本当の個数は、`（積んだ個数） − r` です。

`count[h]` = 積んだ個数が h 以上のマスの個数、とします。マス x に積んで、個数が h になったら、`count[h]` を 1 増やすだけです。

- 全部のマスに1つ以上ある ⇔ `count[r + 1] = N`。このとき r を 1 増やす
- 「y 個以上」 ⇔ 積んだ個数が `y + r` 以上。答えは `count[y + r]`

## 小さい例で確認

入力
```text
2 5
1 1
1 1
2 2
1 2
2 1
```

出力
```text
1
1
```

4 回目で全部から 1 つずつ取り除き、マス 1 に 1 個だけ残ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    height = [0] * (N + 1)
    count = [0] * (Q + 300005)
    removed = 0
    out = []
    for i in range(2, 2 + 2 * Q, 2):
        x = data[i + 1]
        if data[i] == 1:
            height[x] += 1
            count[height[x]] += 1
            if count[removed + 1] == N:
                removed += 1
        else:
            out.append(count[x + removed])
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 1回積むだけなので、取り除くのも1回に1つまでです。

## 覚えておきたいこと

「全部から引く」は、**引いた量を1つ覚えておくだけ**にする。
