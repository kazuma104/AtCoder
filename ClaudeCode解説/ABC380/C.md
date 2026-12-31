# ABC380 C - Move Segment

[問題ページ](https://atcoder.jp/contests/abc380/tasks/abc380_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0 と 1 のかたまりに分けて、入れかえる**

## 問題の要約

0 と 1 の文字列 S の、K 番目の「1 のかたまり」を、K−1 番目のかたまりのすぐ後ろまで動かした文字列を出力してください。

- N ≤ 5×10^5

## 考え方

S を、同じ文字のかたまりに分けます（`itertools.groupby`）。0 のかたまりと 1 のかたまりが、交互に並んでいます。

K 番目の 1 のかたまりを、K−1 番目の直後に動かすのは、K 番目の 1 のかたまりと、その**直前の 0 のかたまりを入れかえる**ことと同じです。

## 小さい例で確認

入力
```text
15 3
010011100011001
```

出力
```text
010011111000001
```

3番目の「11」と、その前の「000」を入れかえます。

## コード

```python
from itertools import groupby

N, K = map(int, input().split())
S = input()
blocks = ["".join(g) for _, g in groupby(S)]
count = 0
for i, b in enumerate(blocks):
    if b[0] == "1":
        count += 1
        if count == K:
            blocks[i - 1], blocks[i] = blocks[i], blocks[i - 1]
            break
print("".join(blocks))
```

計算量：O(N)

## 間違えやすいところ

- 1つ目の 1 のかたまりの前に、0 がないこともあります。順番の数え間違いに注意します。

## 覚えておきたいこと

「かたまり」の問題は、**連続する同じ文字でまとめて**から考える。
