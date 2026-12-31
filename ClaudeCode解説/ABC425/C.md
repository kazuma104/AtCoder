# ABC425 C - Rotate and Sum Query

[問題ページ](https://atcoder.jp/contests/abc425/tasks/abc425_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭の場所をずらし、累積和は2周分**

## 問題の要約

数列 A に、「先頭の要素を最後に移すことを c 回行う」「今の l〜r 番目の合計を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

数列は動かさず、「今の先頭は、もとの何番目か」を `start` に持ちます。c 回移すのは、`start` を c 増やすだけです。

今の l〜r 番目は、もとの `start + l 〜 start + r` 番目です。最後をこえて最初にもどることがあるので、数列を**2周分**つなげた累積和を作っておきます。

## 小さい例で確認

入力
```text
4 3
3 1 4 5
2 1 3
1 3
2 2 4
```

出力
```text
8
8
```

3回移すと (5, 3, 1, 4) です。

## コード

```python
import sys
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    total = [0] + list(accumulate(A + A))
    start = 0
    out = []
    p = 2 + N
    for _ in range(Q):
        if data[p] == 1:
            start = (start + data[p + 1]) % N
            p += 2
        else:
            l, r = data[p + 1], data[p + 2]
            p += 3
            out.append(total[start + r] - total[start + l - 1])
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- start は、いつも N で割った余りにしておきます。

## 覚えておきたいこと

回す操作は**先頭の場所**、輪の区間は**2周分の累積和**。
