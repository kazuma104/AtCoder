# ABC366 B - Vertical Writing

[問題ページ](https://atcoder.jp/contests/abc366/tasks/abc366_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：縦書きに直す**

## 問題の要約

N 個の文字列を、縦書き（1 つ目が一番右）に直して出力してください。足りないところは `*` でうめ、行の最後に `*` は残しません。

- N, 長さ ≤ 100

## 考え方

1. 全部の文字列を、一番長いものに合わせて、右を `*` でうめる（`ljust`）
2. 縦書きは右から読むので、順番を逆にする
3. `zip` で縦に読む
4. 行の右はしの `*` を `rstrip("*")` で取り除く

## 小さい例で確認

入力
```text
3
abc
de
fghij
```

出力
```text
fda
geb
h*c
i
j
```

3 行目は、de に 3 文字目がないので `*` が入ります。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
M = max(len(s) for s in S)
S = [s.ljust(M, "*") for s in S[::-1]]
for col in zip(*S):
    print("".join(col).rstrip("*"))
```

計算量：O(NM)

## 間違えやすいところ

- 途中の `*` は残します。取り除くのは右はしだけです。

## 覚えておきたいこと

長さをそろえるのは `ljust(長さ, 文字)`。
