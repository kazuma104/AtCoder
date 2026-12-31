# ABC416 C - Concat (X-th)

[問題ページ](https://atcoder.jp/contests/abc416/tasks/abc416_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部作って並べる**

## 問題の要約

N 個の文字列から、同じものを何回選んでもよいので K 個を順に選んでつなげます。全部の N^K 通りを辞書順に並べたとき、X 番目の文字列を求めてください。

- N ≤ 10、K ≤ 5、文字列の長さ ≤ 10

## 考え方

`N^K` は多くても 10万通りです。全部作って並べ、X 番目を答えればよいです。

Python では、`itertools.product(S, repeat=K)` で、K 個の選び方が全部出てきます。

## 小さい例で確認

入力
```text
3 2 6
abc
xxx
abc
```

出力
```text
abcxxx
```

abcabc が4つあり、その次が abcxxx です。

## コード

```python
from itertools import product

N, K, X = map(int, input().split())
S = [input() for _ in range(N)]
print(sorted("".join(p) for p in product(S, repeat=K))[X - 1])
```

計算量：O(N^K K log(N^K))

## 間違えやすいところ

- 同じ文字列になるものも、別々に数えます。

## 覚えておきたいこと

通りの数を先に計算して、10万くらいなら**全部作る**。
