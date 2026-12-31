# ABC425 E - Count Sequences 2

[問題ページ](https://atcoder.jp/contests/abc425/tasks/abc425_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：割り算のできない余りは、パスカルの三角形**

## 問題の要約

数 i がちょうど C_i 個ずつ入った列の個数を、M で割った余りで求めてください（M は素数とは限らない。テストケースは T 個）。

- Σ C_i ≤ 5000、M ≤ 10^9、全部の N の合計 ≤ 3×10^5

## 考え方

列の個数は、場所を順に選ぶと考えると、**二項係数の積**です。

- 1 を置く場所：`C(S, C_1)` 通り（S は全部の個数）
- 2 を置く場所：残りから `C(S − C_1, C_2)` 通り
- …

M は素数とは限らないので、階乗の割り算（逆元）は使えません。代わりに、**パスカルの三角形**

```
C(n, k) = C(n − 1, k − 1) + C(n − 1, k)
```

を足し算だけで、n ≤ 5000 まで作ります。約 1250 万個なので、numpy で1行ずつ計算し、場所を節約するために 32 ビットの整数で持ちます。

テストケースが違っても M は同じなので、表は1回作ればよいです。

## 小さい例で確認

入力
```text
2 10
2
2 2
3
1 1 1
```

出力
```text
6
6
```

{1,1,2,2} の並べ方は 6 通りです。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    T, M = data[0], data[1]
    TOP = 5000
    table = np.zeros((TOP + 1, TOP + 1), dtype=np.int32)
    table[0, 0] = 1 % M
    for n in range(1, TOP + 1):
        row = table[n]
        row[1:n + 1] = table[n - 1, :n]
        row[:n] += table[n - 1, :n]
        row[row >= M] -= M
    p = 2
    ns, ks = [], []  # 必要な二項係数を集める
    ends = []
    for _ in range(T):
        N = data[p]
        s = 0
        for c in data[p + 1:p + 1 + N]:
            s += c
            ns.append(s)
            ks.append(c)
        ends.append(len(ns))
        p += 1 + N
    values = table[ns, ks].tolist()
    start = 0
    for end in ends:
        ans = 1 % M
        for v in values[start:end]:
            ans = ans * v % M
        start = end
        print(ans)


main()
```

計算量：O(5000² ÷ 2 + N の合計)

## 間違えやすいところ

- M が素数でないと、`pow(x, M − 2, M)` は逆元になりません。

## 覚えておきたいこと

素数でない数で割った余りの二項係数は、**足し算だけのパスカルの三角形**。
