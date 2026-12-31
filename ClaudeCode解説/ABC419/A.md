# ABC419 A - AtCoder Language

[問題ページ](https://atcoder.jp/contests/abc419/tasks/abc419_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辞書にない単語**

## 問題の要約

`red → SSS`, `blue → FFF`, `green → MMM` と対応しています。単語 S に対応するものを出力してください。なければ `Unknown` です。

## 考え方

辞書を作り、`get(鍵, なかったときの値)` で引きます。

## 小さい例で確認

入力
```text
red
```

出力
```text
SSS
```

表の通りです。

## コード

```python
d = {"red": "SSS", "blue": "FFF", "green": "MMM"}
print(d.get(input(), "Unknown"))
```

計算量：O(1)

## 間違えやすいところ

- `d[S]` だと、ない単語でエラーになります。

## 覚えておきたいこと

なかったときの値は `get` の 2 つ目。
