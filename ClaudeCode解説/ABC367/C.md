# ABC367 C - Enumerate Sequences

[問題ページ](https://atcoder.jp/contests/abc367/tasks/abc367_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の組み合わせを、辞書順に作る**

## 問題の要約

i 番目が 1 以上 R_i 以下で、合計が K の倍数になる長さ N の整数列を、辞書順に全部出力してください。

- N ≤ 8、R_i ≤ 5

## 考え方

数列は多くても `5^8` = 約39万通りなので、全部作って、合計を調べられます。

`itertools.product` に、範囲を順番に渡すと、辞書順（左の数が小さいものから）に全部の組み合わせを作ってくれます。

## 小さい例で確認

入力
```text
2 3
2 3
```

出力
```text
1 2
2 1
```

6通りのうち、合計が 3 のものは2つです。

## コード

```python
from itertools import product

N, K = map(int, input().split())
R = list(map(int, input().split()))
for A in product(*[range(1, r + 1) for r in R]):
    if sum(A) % K == 0:
        print(*A)
```

計算量：O(5^N × N)

## 間違えやすいところ

- 1つもないときは、何も出力しません。

## 覚えておきたいこと

「全部の組み合わせ」は、`itertools.product` で**辞書順に**作れる。
