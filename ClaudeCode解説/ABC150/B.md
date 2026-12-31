# ABC150 B - Count ABC

[問題ページ](https://atcoder.jp/contests/abc150/tasks/abc150_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：続いた3文字を数える**

## 問題の要約

文字列 S の中に、`ABC` が続いて出てくる場所の数を求めてください。

## 考え方

`S.count("ABC")` で数えられます。`count` は重なる場所を数えませんが、`ABC` 同士は重なることがないので、問題ありません。

## 小さい例で確認

入力
```text
10
ZABCDBABCQ
```

出力
```text
2
```

2 か所にあります。

## コード

```python
N = int(input())
print(input().count("ABC"))
```

計算量：O(N)

## 間違えやすいところ

- `AAA` の中の `AA` のように、重なるものを数えるときは `count` は使えません。

## 覚えておきたいこと

続いた文字列の個数は `count`（**重ならない場合だけ**）。
