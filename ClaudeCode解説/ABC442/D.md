# ABC442 D - Swap and Range Sum

[問題ページ](https://atcoder.jp/contests/abc442/tasks/abc442_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣同士の交換なら、累積和は1か所しか変わらない**

## 問題の要約

数列 A に、「A_x と A_{x+1} を入れかえる」「l〜r 番目の合計を答える」を Q 回行ってください。

- N ≤ 2×10^5、Q ≤ 5×10^5

## 考え方

**累積和** `s[i]` = 最初の i 個の合計、を持ちます。区間の合計は `s[r] − s[l − 1]` です。

A_x と A_{x+1} を入れかえても、合計が変わるのは `s[x]` だけです。`s[x + 1]` から先は、どちらも含むので変わりません。

新しい `s[x]` は、`s[x − 1] + （もとの A_{x+1}）` です。もとの `A_{x+1}` は `s[x + 1] − s[x]` なので、

```
s[x] = s[x − 1] + s[x + 1] − s[x]
```

だから、どちらの操作も O(1) です。

## 小さい例で確認

入力
```text
4 3
1 2 3 4
2 2 3
1 1
2 2 4
```

出力
```text
5
8
```

入れかえた後は (2, 1, 3, 4) です。

## コード

```python
import sys
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    s = [0] + list(accumulate(data[2:2 + N]))
    out = []
    p = 2 + N
    for _ in range(Q):
        if data[p] == 1:
            x = data[p + 1]
            s[x] = s[x - 1] + s[x + 1] - s[x]
            p += 2
        else:
            out.append(s[data[p + 2]] - s[data[p + 1] - 1])
            p += 3
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 離れた2つの交換なら、この方法は使えません（BIT が必要）。

## 覚えておきたいこと

操作の後に**何が変わらないか**を調べると、簡単になることがある。
