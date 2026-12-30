# ABC483 F - Sum of Mod of Linear

[問題ページ](https://atcoder.jp/contests/abc483/tasks/abc483_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値が B だけ下がる x を、全部の x について集める**

## 問題の要約

N 組の (A_i, B_i) があります。Q 個の質問 x ごとに、`Σ ((x + A_i) mod B_i)` を答えてください。

- N ≤ 5×10^5、0 ≤ A_i < B_i ≤ 5×10^5、x ≤ 5×10^5

## 考え方

x を 1 増やすと、どの項も 1 増えます。ただし、`x + A_i` が B_i の倍数になった所で、B_i だけ下がります。

```
答え(x) = N x + ΣA_i − （ x までの、下がる量の合計 ）
```

だから、「x ちょうどで下がる量」 `D[x]` を作り、累積和を取れば、全部の x の答えが分かります。組 i は、`x = B_i − A_i, 2B_i − A_i, …` で B_i 下がります。

### 小さい B と、大きい B

- **B が 1000 以下**：B が同じ組をまとめ、「余りごとの下がる量」の長さ B の列を作る。D を幅 B の表に折りたためば、全部の行に、同じ列を足すだけ。1 つの B で、足す回数は 5×10^5 くらい。numpy で 1000 回なら間に合う
- **B が 1000 より大きい**：下がる回数は 500 回以下。「k 回目に下がる場所」を、全部の組についてまとめて numpy で足す

大きい B でも、同じ B の組がとても多いときは、小さい B と同じ方法の方が速いので、そちらを使います。

## 小さい例で確認

入力
```text
2
1 3
0 2
3
0
1
5
```

出力
```text
1
3
1
```

x = 5 では、6 mod 3 = 0、5 mod 2 = 1 です。

## コード

```python
import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    A, B = data[1:2 * N + 1:2], data[2:2 * N + 2:2]
    X = data[2 * N + 2:]
    TOP = 500001
    D = np.zeros(2 * TOP + 10, dtype=np.int64)  # はみ出す分も用意しておく
    first = B - A  # 初めて下がる場所

    amount = np.bincount(B, minlength=TOP)
    table = (np.arange(TOP) <= 1000) | (amount * 8 >= np.arange(TOP))
    table &= amount > 0
    in_table = table[B]
    order = np.argsort(B[in_table], kind="stable")
    values = B[in_table][order]
    places = first[in_table][order]
    start = 0
    for b in np.flatnonzero(table).tolist():
        end = start + int(amount[b])
        row = np.bincount(places[start:end] % b, minlength=b) * b
        rows = TOP // b + 1
        D[:rows * b].reshape(rows, b)[:] += row
        start = end

    b = B[~in_table]
    place = first[~in_table]
    while len(b):  # k 回目に下がる場所
        D[:TOP] += np.bincount(place, b, TOP).astype(np.int64)
        place = place + b
        ok = place < TOP
        b, place = b[ok], place[ok]
    D[0] = 0
    down = np.cumsum(D[:TOP])
    print("\n".join(map(str, (X * N + int(A.sum()) - down[X]).tolist())))


main()
```

計算量：O(√N くらい × X の範囲 + Q)

## 間違えやすいところ

- `A_i < B_i` なので、x = 0 では、まだ1回も下がっていません。

## 覚えておきたいこと

「倍数ごとに起こること」の合計は、**小さい数は余りの表、大きい数は1つずつ**（平方分割）。
