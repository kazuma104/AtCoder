# ABC179 A - Plural Form

[問題ページ](https://atcoder.jp/contests/abc179/tasks/abc179_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の文字で分ける**

## 問題の要約

単語 S の最後が `s` なら `es` を、そうでなければ `s` を後ろにつけて出力してください。

## 考え方

最後の文字 `S[-1]` を調べて分けます。

## 小さい例で確認

入力
```text
apple
```

出力
```text
apples
```

最後は e なので s をつけます。

## コード

```python
S = input()
print(S + "es" if S[-1] == "s" else S + "s")
```

計算量：O(1)

## 間違えやすいところ

- 途中にある s は関係ありません。

## 覚えておきたいこと

最後の文字は `[-1]`。
