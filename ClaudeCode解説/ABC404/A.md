# ABC404 A - Not Found

[問題ページ](https://atcoder.jp/contests/abc404/tasks/abc404_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ない文字を1つ**

## 問題の要約

文字列に含まれない小文字を、1 つ出力してください。

## 考え方

a から z まで順に調べ、含まれないものを見つけたら出力して終わります。長さが 25 以下なので、必ず見つかります。

## 小さい例で確認

入力
```text
abcdfhijklmnopqrstuvwxyz
```

出力
```text
e
```

e と g がありません。

## コード

```python
S = input()
for c in "abcdefghijklmnopqrstuvwxyz":
    if c not in S:
        print(c)
        break
```

計算量：O(1)

## 間違えやすいところ

- 見つけたら `break` で止めて、1 つだけ出力します。

## 覚えておきたいこと

ない文字は**順に調べる**。
