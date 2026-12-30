# ABC348 F - Oddly Similar

[問題ページ](https://atcoder.jp/contests/abc348/tasks/abc348_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：偶数か奇数かだけを、ビットでまとめて計算**

## 問題の要約

長さ M の数列が N 個あります。2つの数列で、同じ場所の値が等しい場所の個数が**奇数**であるとき、「似ている」といいます。似ている組は何個ありますか。

- N, M ≤ 2000、値は 999 以下

## 考え方

全部の組をそのまま調べると、`2000² ÷ 2 × 2000` = 40億回です。偶数か奇数かだけが必要なので、**ビットでまとめて**計算します。

数列 i について、N ビットの整数 `row[i]` を用意します。j 番目のビットは、「数列 i と j で、等しい場所の個数が奇数か」です。

場所 k ごとに、

1. 値 v について、`mask[v]` = 「k 番目の値が v である数列」の番号を集めたビットの列、を作る
2. それぞれの数列 i について、`row[i] ^= mask[A[i][k]]`

とします。xor は、個数の偶数・奇数を入れかえる計算です。

Python の整数は、2000 ビットの xor も一瞬なので、全体で `N × M` = 400万回の計算で済みます。

最後に、全部の row の 1 の個数を数えます。自分自身との一致は M 個なので、M が奇数なら N 個引き、2で割ります。

## 小さい例で確認

入力
```text
3 3
1 2 3
1 3 4
2 3 4
```

出力
```text
1
```

1番目と2番目は、1か所だけ同じです。

## コード

```python
import sys


def main():
    input = sys.stdin.readline
    N, M = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(N)]
    row = [0] * N
    bits = [1 << i for i in range(N)]
    for column in zip(*A):
        mask = [0] * 1000
        for a, b in zip(column, bits):
            mask[a] |= b
        row = [r ^ mask[a] for r, a in zip(row, column)]
    total = sum(bin(r).count("1") for r in row)
    if M % 2 == 1:
        total -= N  # 自分自身
    print(total // 2)


main()
```

計算量：O(N M × N ÷ 64)

## 間違えやすいところ

- 組 (i, j) と (j, i) を両方数えているので、2で割ります。

## 覚えておきたいこと

偶数か奇数かだけなら、**大きな整数の xor** で、まとめて計算できる。
