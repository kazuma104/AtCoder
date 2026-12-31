# ABC259 C - XX to XXX

[問題ページ](https://atcoder.jp/contests/abc259/tasks/abc259_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ文字が続く長さにまとめる**

## 問題の要約

文字列 S の中で「同じ文字が2つ並んでいる所の間に、同じ文字を1つ入れる」操作を何度でもできます。S を T にできるか判定してください。

- 長さ ≤ 2×10^5

## 考え方

S と T を「文字と、続いている個数」の列にまとめます（**ランレングス圧縮**）。例えば `abbaac` は `a1 b2 a2 c1` です。

操作でできるのは、**2個以上続いている所を長くすること**だけです。だから、S と T のそれぞれのまとまりについて、

- 文字が同じ
- 個数が同じ。または、S の個数が2以上で、T の方が多い

が全部成り立てば Yes です。まとまりの数も同じでなければなりません。

## 小さい例で確認

入力
```text
abbc
abbbbc
```

出力
```text
Yes
```

b2 を b4 に伸ばせます。

## コード

```python
from itertools import groupby


def compress(s):
    return [(c, len(list(group))) for c, group in groupby(s)]


S = compress(input())
T = compress(input())
ok = len(S) == len(T)
for (c, a), (d, b) in zip(S, T):
    if c != d or not (a == b or 2 <= a < b):
        ok = False
print("Yes" if ok else "No")
```

計算量：O(|S| + |T|)

## 間違えやすいところ

- 1個だけの文字は、増やすことができません。

## 覚えておきたいこと

「続いている文字」の問題は、**ランレングス圧縮**してくらべる。
