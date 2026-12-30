# ABC165 D - Floor Function

[問題ページ](https://atcoder.jp/contests/abc165/tasks/abc165_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：式を簡単にする**

## 問題の要約

0 以上 N 以下の整数 x について、`floor(A×x÷B) − A × floor(x÷B)` の最大値を求めてください。

- A ≤ 10^6、B, N ≤ 10^12

## 考え方

x を `x = B×q + r`（r は余り）と書くと、

```
floor(A(Bq + r) ÷ B) − A×q = A×q + floor(A×r÷B) − A×q = floor(A×r ÷ B)
```

つまり、値は**余り r だけ**で決まり、r が大きいほど大きくなります。

r の最大は `B − 1` ですが、N がそれより小さければ N までしか選べません。だから、x = `min(B − 1, N)` のときが最大です。

## 小さい例で確認

入力
```text
5 7 4
```

出力
```text
2
```

x = 4 で floor(20÷7) = 2 です。

## コード

```python
A, B, N = map(int, input().split())
x = min(B - 1, N)
print(A * x // B)
```

計算量：O(1)

## 間違えやすいところ

- x を全部試すと、10^12 回になります。

## 覚えておきたいこと

割り算の式は、**商と余りに分けて**書き直す。
