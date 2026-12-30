# ABC470 C - Inc, Dec, Xor

[問題ページ](https://atcoder.jp/contests/abc470/tasks/abc470_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0 でないものだけを、本当に 1 ずつ減らす**

## 問題の要約

長さ N の数列 A（最初は全部 0）に、「A_x を 1 増やす」「1 以上のものを全部 1 減らす」を合わせて Q 回行います。毎回、全部の XOR を答えてください。

- N, Q ≤ 5×10^5

## 考え方

「全部を 1 減らす」のは大変そうですが、減らすのは **0 でないものだけ**です。

減らす回数の合計は、増やした回数の合計をこえません。増やすのは1回に1つなので、減らすのも、全部で Q 回以下です。だから、**本当に1つずつ減らしても間に合います**。

0 でない要素の番号をリストで持ち、減らして 0 になったものは、リストから外します。

XOR は、値が a から b に変わるとき、`答え ^= a ^ b` で直せます。

## 小さい例で確認

入力
```text
3 5
1 1
1 1
1 3
2
2
```

出力
```text
1
2
3
1
0
```

(2, 0, 1) → (1, 0, 0) → (0, 0, 0) です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = [0] * (N + 1)
    alive = []  # 0 でない要素
    ans = 0
    out = []
    p = 2
    for _ in range(Q):
        if data[p] == 1:
            x = data[p + 1]
            p += 2
            a = A[x]
            if a == 0:
                alive.append(x)
            A[x] = a + 1
            ans ^= a ^ (a + 1)
        else:
            p += 1
            rest = []
            for x in alive:
                a = A[x]
                A[x] = a - 1
                ans ^= a ^ (a - 1)
                if a > 1:
                    rest.append(x)
            alive = rest
        out.append(ans)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 0 のものまで毎回調べると、O(N Q) になります。

## 覚えておきたいこと

減らす回数は、**増やした回数をこえない**。合計で考えれば、そのまま行っても速い。
