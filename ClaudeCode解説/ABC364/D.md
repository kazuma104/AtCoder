# ABC364 D - K-th Nearest

[問題ページ](https://atcoder.jp/contests/abc364/tasks/abc364_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：近い K 個は、並べた列の連続する部分**

## 問題の要約

数直線上に N 個の点 A があります。質問 (b, k) ごとに、b から k 番目に近い点までの距離を答えてください。

- N, Q ≤ 10^5

## 考え方

A を小さい順に並べておくと、b に近い k 個は、必ず**連続する k 個**になります。始まりを l とすると、答えは `max( |b − A_l|, |b − A_{l+k−1}| )` です。

正しい l を**二分探索**で探します。始まりを m にするか、もっと右にするかは、`A_m` と `A_{m+k}` のどちらが b に近いかで決まります。

- `b − A_m > A_{m+k} − b`：A_m より A_{m+k} の方が近いので、右へずらす
- そうでなければ、m 以下でよい

1回の質問が O(log N) です。

## 小さい例で確認

入力
```text
4 2
-3 -1 5 6
-2 3
2 1
```

出力
```text
7
3
```

−2 に近い3個は −3, −1, 5 で、一番遠い 5 までは 7 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = sorted(data[2:2 + N])
    out = []
    for q in range(2 + N, 2 + N + 2 * Q, 2):
        b, k = data[q], data[q + 1]
        low, high = 0, N - k
        while low < high:
            m = (low + high) // 2
            if b - A[m] > A[m + k] - b:
                low = m + 1
            else:
                high = m
        out.append(max(abs(b - A[low]), abs(b - A[low + k - 1])))
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- b がどの点よりも左（右）にあるときも、同じ式で正しく動きます。

## 覚えておきたいこと

「近い k 個」は、**並べた列の、連続する k 個**。
