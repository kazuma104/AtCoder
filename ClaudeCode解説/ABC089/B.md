# ABC089 B - Hina Arare

[問題ページ](https://atcoder.jp/contests/abc089/tasks/abc089_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：種類の数で分ける**

## 問題の要約

N 個のひなあられの色（P, W, G, Y）があります。3 種類なら `Three`、4 種類なら `Four` を出力してください。

## 考え方

P, W, G は必ず入っています。だから、`Y` があるかだけを調べればよいです。

## 小さい例で確認

入力
```text
6
G W Y P Y W
```

出力
```text
Four
```

Y があります。

## コード

```python
N = int(input())
print("Four" if "Y" in input() else "Three")
```

計算量：O(N)

## 間違えやすいところ

- 出力は数字ではなく、英語の単語です。

## 覚えておきたいこと

必ず成り立つことが書かれていれば、**調べることを減らせる**。
