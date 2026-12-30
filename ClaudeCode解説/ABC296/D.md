# ABC296 D - M<=ab

[問題ページ](https://atcoder.jp/contests/abc296/tasks/abc296_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい方を √M まで試す**

## 問題の要約

1 以上 N 以下の整数 a, b の積で表せる、M 以上の最小の整数を求めてください（なければ −1）。

- N, M ≤ 10^12

## 考え方

a を小さい方（a ≤ b）とします。a を決めると、`a × b ≥ M` となる最小の b は `M ÷ a`（切り上げ）です。b が N 以下なら、`a × b` が候補になります。

a はどこまで試せばよいでしょうか。`a = √M`（切り上げ）なら、b も a 以下になります。だから、それより大きい a を試しても、a と b を入れかえたものになるだけです。

よって、a は `√M`（切り上げ）まで、約100万回で済みます。

## 小さい例で確認

入力
```text
5 7
```

出力
```text
8
```

2 × 4 = 8 です。

## コード

```python
from math import isqrt


def main():
    N, M = map(int, input().split())
    ans = 10**18
    for a in range(1, min(N, isqrt(M) + 1) + 1):
        b = (M + a - 1) // a
        if b <= N and a * b < ans:
            ans = a * b
    print(ans if ans < 10**18 else -1)


main()
```

計算量：O(√M)

## 間違えやすいところ

- N が小さいと、√M まで行く前に a が N をこえます。

## 覚えておきたいこと

積の問題は、**小さい方を √ まで試す**。
