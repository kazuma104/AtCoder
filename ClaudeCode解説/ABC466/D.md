# ABC466 D - Placing Rooks

[問題ページ](https://atcoder.jp/contests/abc466/tasks/abc466_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行でも列でも、最後の操作だったものだけが残る**

## 問題の要約

N×N のマス目に、「R_i 行目のコマを全部取り、C_i 列目のコマを全部取り、(R_i, C_i) にコマを置く」を M 回行います。最後のコマの個数を求めてください。

- N, M ≤ 3×10^5

## 考え方

i 回目に置いたコマが最後まで残るのは、その後の操作に、**同じ行も、同じ列も出てこない**ときです。

つまり、「行 R_i の最後の操作が i」かつ「列 C_i の最後の操作が i」です。

行ごと、列ごとに、最後の操作の番号を覚えておき、全部の操作について調べます。

## 小さい例で確認

入力
```text
3 4
1 1
2 2
1 2
3 1
```

出力
```text
2
```

3 回目の (1, 2) と、4 回目の (3, 1) が残ります。

## コード

```python
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
row = [0] * (N + 1)
column = [0] * (N + 1)
R, C = data[2::2], data[3::2]
for i in range(M):
    row[R[i]] = i
    column[C[i]] = i
print(sum(row[R[i]] == i and column[C[i]] == i for i in range(M)))
```

計算量：O(N + M)

## 間違えやすいところ

- 取り除かれたコマの行や列も、「最後の操作」には入ります。

## 覚えておきたいこと

上書きや取り除きの問題は、**後ろから見て、最後の操作だけ**が残る。
