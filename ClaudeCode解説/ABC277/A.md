# ABC277 A - ^{-1}

[問題ページ](https://atcoder.jp/contests/abc277/tasks/abc277_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値の場所を探す**

## 問題の要約

1〜N の並べ替え P の中で、値が X の場所（1 から数える）を求めてください。

## 考え方

`P.index(X)` は、0 から数えた場所を返すので、1 を足します。

## 小さい例で確認

入力
```text
4 3
2 3 1 4
```

出力
```text
2
```

2 番目が 3 です。

## コード

```python
N, X = map(int, input().split())
print(list(map(int, input().split())).index(X) + 1)
```

計算量：O(N)

## 間違えやすいところ

- P の X 番目の値ではありません。

## 覚えておきたいこと

値の場所は `index`。
