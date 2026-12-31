# ABC457 C - Long Sequence

[問題ページ](https://atcoder.jp/contests/abc457/tasks/abc457_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：どの数列の中に入るかを、長さで調べる**

## 問題の要約

N 個の数列 A_1, …, A_N があり、A_1 を C_1 回、A_2 を C_2 回、… と順につなげて、数列 B を作ります。B の K 番目を求めてください。

- 長さの合計 ≤ 2×10^5、C_i ≤ 10^9

## 考え方

B はとても長いので、作れません。数列 i の部分の長さは `C_i × L_i` です。

前から順に、

- K が `C_i × L_i` より大きいなら、その分を K から引いて、次へ
- そうでなければ、K 番目は数列 i の部分にある。長さ L_i のくり返しなので、`(K − 1) を L_i で割った余り` 番目（0 から数える）

## 小さい例で確認

入力
```text
2 8
2 5 6
3 1 2 3
2 4
```

出力
```text
1
```

最初の部分が 4 個なので、次の部分の 4 番目です。

## コード

```python
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, K = data[0], data[1]
A = []
p = 2
for _ in range(N):
    A.append(data[p + 1:p + 1 + data[p]])
    p += 1 + data[p]
for a, c in zip(A, data[p:]):
    if K <= len(a) * c:
        print(a[(K - 1) % len(a)])
        break
    K -= len(a) * c
```

計算量：O(長さの合計)

## 間違えやすいところ

- 1番目から数える K を、0 から数える場所に直すときに、1 を引きます。

## 覚えておきたいこと

くり返しの列の K 番目は、**長さで飛ばして、最後は余り**。
