# ABC237 B - Matrix Transposition

[問題ページ](https://atcoder.jp/contests/abc237/tasks/abc237_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列を入れかえる**

## 問題の要約

H 行 W 列の表の、行と列を入れかえた（転置した）W 行 H 列の表を出力してください。

- H × W ≤ 10^5

## 考え方

`zip(*A)` は、A の全部の行を同時に進めて、「1 列目の集まり」「2 列目の集まり」… を順に返します。これが転置です。

## 小さい例で確認

入力
```text
4 3
1 2 3
4 5 6
7 8 9
10 11 12
```

出力
```text
1 4 7 10
2 5 8 11
3 6 9 12
```

1 列目が 1 行目になります。

## コード

```python
H, W = map(int, input().split())
A = [input().split() for _ in range(H)]
for col in zip(*A):
    print(*col)
```

計算量：O(HW)

## 間違えやすいところ

- 出力は W 行 H 列です。

## 覚えておきたいこと

行と列の入れかえは `zip(*A)`。
