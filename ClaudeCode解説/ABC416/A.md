# ABC416 A - Vacation Validation

[問題ページ](https://atcoder.jp/contests/abc416/tasks/abc416_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：切り取って調べる**

## 問題の要約

`o` と `x` の文字列の、L〜R 文字目が全部 `o` なら `Yes`、違えば `No` を出力してください。

## 考え方

その部分を切り取り、`x` がないかを調べます。

## 小さい例で確認

入力
```text
10 6 8
xoxxooooxo
```

出力
```text
Yes
```

6〜8 文字目は ooo です。

## コード

```python
N, L, R = map(int, input().split())
print("No" if "x" in input()[L - 1:R] else "Yes")
```

計算量：O(N)

## 間違えやすいところ

- 範囲の外の `x` は関係ありません。

## 覚えておきたいこと

L〜R 文字目は `[L - 1:R]`。
