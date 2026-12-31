# ABC171 A - αlphabet

[問題ページ](https://atcoder.jp/contests/abc171/tasks/abc171_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大文字か小文字か**

## 問題の要約

英字 1 文字が、大文字なら `A`、小文字なら `a` を出力してください。

## 考え方

`isupper()` は、大文字のときに True になります。

## 小さい例で確認

入力
```text
B
```

出力
```text
A
```

B は大文字です。

## コード

```python
print("A" if input().isupper() else "a")
```

計算量：O(1)

## 間違えやすいところ

- 入力された文字そのものを出力するのではありません。

## 覚えておきたいこと

大文字は `isupper()`、小文字は `islower()`。
