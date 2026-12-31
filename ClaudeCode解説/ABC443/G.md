# ABC443 G - Another Mod of Linear Problem

[問題ページ](https://atcoder.jp/contests/abc443/tasks/abc443_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「余りが k より大きい」を、切り捨ての割り算の差にする**

## 問題の要約

`X_k = (A k + B) mod M` とします。0 ≤ k < N で、`X_k > k` となる k の個数を求めてください（テストケースは T 個）。

- T ≤ 3×10^5、N ≤ M ≤ 10^9

## 考え方

k 番目が条件に合うかどうかを、**切り捨ての割り算**で表します。`A k + B = q M + X_k` とすると、

```
⌊(A k + B − (k + 1)) ÷ M⌋ = q + ⌊(X_k − (k + 1)) ÷ M⌋
```

`X_k` も `k + 1` も 0〜M の間なので、後ろの項は、

- `X_k ≥ k + 1`（条件に合う）なら 0
- そうでなければ −1

です。だから、条件に合う個数は、

```
N + Σ ⌊((A − 1) k + B − 1) ÷ M⌋ − Σ ⌊(A k + B) ÷ M⌋
```

どちらも、「1次式の切り捨ての割り算の合計」（**床関数の和**）で、ユークリッドの互除法と同じ速さで計算できます。

A − 1 や B − 1 が −1 になるときは、M を足して 0 以上にし、足しすぎた分を引きます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
5 7 3 1
4 10 0 2
```

出力
```text
3
2
```

1つ目の X は 1, 4, 0, 3, 6 です。

## コード

```python
import sys


def floor_sum(n, m, a, b):  # Σ_{k=0}^{n-1} floor((a k + b) / m)（a, b は 0 以上）
    ans = 0
    while True:
        ans += n * (n - 1) // 2 * (a // m) + n * (b // m)
        a %= m
        b %= m
        top = a * n + b
        if top < m:
            return ans
        n, b = top // m, top % m
        a, m = m, a


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for i in range(1, 1 + 4 * data[0], 4):
        N, M, A, B = data[i], data[i + 1], data[i + 2], data[i + 3]
        ans = N - floor_sum(N, M, A, B)
        a, b = A - 1, B - 1
        if a < 0:
            a += M
            ans -= N * (N - 1) // 2
        if b < 0:
            b += M
            ans -= N
        out.append(ans + floor_sum(N, M, a, b))
    print("\n".join(map(str, out)))


main()
```

計算量：O(T log M)

## 間違えやすいところ

- 「k より大きい」と「k 以上」を取りちがえると、1 ずれます。

## 覚えておきたいこと

「余りがある値以上」は、**切り捨ての割り算の差**で 0 か 1 になる。あとは床関数の和。
