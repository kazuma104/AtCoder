# ABC427 B - Sum of Digits Sequence

[問題ページ](https://atcoder.jp/contests/abc427/tasks/abc427_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前から順に求める**

## 問題の要約

f(x) を x の各桁の和とします。`A_0 = 1`、`A_i = f(A_0) + f(A_1) + … + f(A_{i−1})` のとき、A_N を求めてください。

- N ≤ 100

## 考え方

A_0 から順に求めます。A_i は、A_{i−1} までの桁の和の合計なので、リストに全部残しておけば、書かれた通りに計算できます。

## 小さい例で確認

入力
```text
6
```

出力
```text
23
```

1, 1, 2, 4, 8, 16, 23 です。

## コード

```python
N = int(input())
A = [1]
for _ in range(N):
    A.append(sum(sum(map(int, str(x))) for x in A))
print(A[N])
```

計算量：O(N²)

## 間違えやすいところ

- A_1 は f(1) = 1 です。A_0 も 1 なので、番号がずれないように気をつけます。

## 覚えておきたいこと

前の値だけで決まる列は、**順に求めてリストに残す**。
