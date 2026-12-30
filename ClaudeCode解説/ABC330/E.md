# ABC330 E - Mex and Update

[問題ページ](https://atcoder.jp/contests/abc330/tasks/abc330_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使われていない数を、ヒープに入れておく**

## 問題の要約

数列 A に対して、「A_i を x に変え、A に含まれない最小の 0 以上の整数（mex）を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

数が N 個なので、mex は必ず `0 〜 N` のどれかです。N より大きい数は無視できます。

- `count[v]` = 値 v の個数
- `missing` = 「個数が 0 の値」を入れた**ヒープ**

とします。値の個数が 1 から 0 になったら、ヒープに入れます。

個数が 0 から 1 になったとき、ヒープの途中から取り除くのは大変なので、そのままにしておきます。答えるときに、一番小さいものを見て、もう使われていれば捨てます。

## 小さい例で確認

入力
```text
8 5
2 0 2 2 1 1 2 5
4 3
4 4
6 3
8 1000000000
2 1
```

出力
```text
4
3
6
5
0
```

最初の変更後は {0, 1, 2, 3, 5} があり、答えは 4 です。

## コード

```python
import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    count = [0] * (N + 1)
    for a in A:
        if a <= N:
            count[a] += 1
    missing = [v for v in range(N + 1) if count[v] == 0]
    heapify(missing)
    out = []
    for q in range(2 + N, 2 + N + 2 * Q, 2):
        i, x = data[q] - 1, data[q + 1]
        old = A[i]
        if old <= N:
            count[old] -= 1
            if count[old] == 0:
                heappush(missing, old)
        A[i] = x
        if x <= N:
            count[x] += 1
        while count[missing[0]] > 0:
            heappop(missing)
        out.append(missing[0])
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 同じ値が何度もヒープに入ることがありますが、個数を見て捨てれば問題ありません。

## 覚えておきたいこと

「一番小さい、ないもの」は、**ないものをヒープに入れて**、古くなったものは後で捨てる。
