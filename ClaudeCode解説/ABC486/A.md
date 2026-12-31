# ABC486 A - Phonetic Alphabet

[問題ページ](https://atcoder.jp/contests/abc486/tasks/abc486_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字を単語に直す**

## 問題の要約

A, B, C の文字列を、1 文字ずつ `Alpha`, `Bravo`, `Charlie` に直し、空白区切りで出力してください。

## 考え方

辞書を作り、1 文字ずつ引きます。

## 小さい例で確認

入力
```text
3
CAB
```

出力
```text
Charlie Alpha Bravo
```

順番はそのままです。

## コード

```python
N = int(input())
d = {"A": "Alpha", "B": "Bravo", "C": "Charlie"}
print(*[d[c] for c in input()])
```

計算量：O(N)

## 間違えやすいところ

- `replace` を順に使うと、直した後の単語の中の文字まで変わることがあります。

## 覚えておきたいこと

文字から単語へは**辞書**。
