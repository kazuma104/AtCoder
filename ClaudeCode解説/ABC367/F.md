# ABC367 F - Rearrange Query

[問題ページ](https://atcoder.jp/contests/abc367/tasks/abc367_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値ごとに乱数を割り当てて、合計をくらべる**

## 問題の要約

数列 A の l〜r 番目を並べ替えて、数列 B の L〜R 番目と同じにできるかを、Q 回答えてください。

- N, Q ≤ 2×10^5

## 考え方

並べ替えて同じになるのは、「どの値も、同じ個数ずつ入っている」ときです。

個数を全部くらべると遅いので、**ハッシュ**を使います。値 1〜N に、それぞれ大きな乱数を割り当て、範囲の中の乱数の合計をくらべます。

- 中身が同じなら、合計は必ず同じ
- 中身が違うのに合計が同じになることは、64 ビットの乱数なら、まず起こらない

範囲の合計は、累積和で O(1) で求まります。numpy の 64 ビット整数は、あふれた分を捨てる（2^64 で割った余りになる）ので、そのままくらべて大丈夫です。

## 小さい例で確認

入力
```text
3 2
1 2 1
2 1 3
1 2 1 2
2 3 2 3
```

出力
```text
Yes
No
```

2つ目は {2, 1} と {1, 3} です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, Q = int(data[0]), int(data[1])
rng = np.random.default_rng()
code = rng.integers(0, 2**63, N + 1, dtype=np.uint64)
A = np.zeros(N + 1, dtype=np.uint64)
B = np.zeros(N + 1, dtype=np.uint64)
A[1:] = np.cumsum(code[data[2:2 + N]])
B[1:] = np.cumsum(code[data[2 + N:2 + 2 * N]])
l, r, L, R = data[2 + 2 * N:].reshape(-1, 4).T
same = (A[r] - A[l - 1]) == (B[R] - B[L - 1])
print("\n".join("Yes" if x else "No" for x in same.tolist()))
```

計算量：O(N + Q)

## 間違えやすいところ

- 値そのものの合計だと、{1, 4} と {2, 3} が同じになってしまいます。

## 覚えておきたいこと

「並べ替えて同じか」は、**値ごとの乱数の合計**でくらべる。
