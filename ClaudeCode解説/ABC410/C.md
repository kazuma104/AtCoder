# ABC410 C - Rotatable Array

[問題ページ](https://atcoder.jp/contests/abc410/tasks/abc410_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：列は動かさず、先頭の場所だけを動かす**

## 問題の要約

数列 A（最初は A_i = i）に、「A_p を x に変える」「A_p を答える」「先頭の要素を最後に移すことを k 回行う」を Q 回行ってください。

- N ≤ 10^6、Q ≤ 3×10^5、k ≤ 10^9

## 考え方

本当に要素を動かすと、時間がかかります。

そこで、「**今の先頭は、もとの列の何番目か**」を変数 `start` に持ちます。k 回移すのは、`start` を k 増やすだけです（N で割った余り）。

今の p 番目は、もとの列の `(start + p − 1) mod N` 番目です。

## 小さい例で確認

入力
```text
5 4
2 3
1 2 100
3 3
2 4
```

出力
```text
3
100
```

(1, 100, 3, 4, 5) を3回回すと (4, 5, 1, 100, 3) です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(range(1, N + 1))
start = 0
out = []
for _ in range(Q):
    q = list(map(int, input().split()))
    if q[0] == 1:
        A[(start + q[1] - 1) % N] = q[2]
    elif q[0] == 2:
        out.append(A[(start + q[1] - 1) % N])
    else:
        start = (start + q[1]) % N
print("\n".join(map(str, out)))
```

計算量：O(N + Q)

## 間違えやすいところ

- 1 番から数える p を、0 番からの場所に直します。

## 覚えておきたいこと

「全体を回す」操作は、**先頭の場所をずらすだけ**。
