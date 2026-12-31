# ABC189 A - Slot

[問題ページ](https://atcoder.jp/contests/abc189/tasks/abc189_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部同じか**

## 問題の要約

3 文字が全部同じなら `Won`、違えば `Lost` を出力してください。

## 考え方

種類の数が 1 なら、全部同じです。

## 小さい例で確認

入力
```text
SSS
```

出力
```text
Won
```

全部 S です。

## コード

```python
print("Won" if len(set(input())) == 1 else "Lost")
```

計算量：O(1)

## 間違えやすいところ

- 2 文字だけ同じ場合は `Lost` です。

## 覚えておきたいこと

全部同じ ＝ **種類が 1 つ**。
