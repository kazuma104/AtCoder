# ABC289 A - flip

[問題ページ](https://atcoder.jp/contests/abc289/tasks/abc289_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0 と 1 を入れかえる**

## 問題の要約

0 と 1 の文字列の、0 と 1 を入れかえて出力してください。

## 考え方

1 文字ずつ変えて、つなげます。`translate` を使うと、同時に置きかえられます。

## 小さい例で確認

入力
```text
01
```

出力
```text
10
```

0 が 1 に、1 が 0 になります。

## コード

```python
print(input().translate(str.maketrans("01", "10")))
```

計算量：O(|S|)

## 間違えやすいところ

- `replace` を 2 回使うと、全部同じ文字になってしまいます。

## 覚えておきたいこと

同時の置きかえは `translate`。
