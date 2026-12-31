# ABC049 A - 居合を終え、青い絵を覆う

[問題ページ](https://atcoder.jp/contests/abc049/tasks/abc049_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字列に含まれるか**

## 問題の要約

英小文字 c が母音（a, e, i, o, u）なら `vowel`、そうでなければ `consonant` を出力してください。

## 考え方

`c in "aiueo"` で、5 つのどれかと同じかを一度に調べられます。

## 小さい例で確認

入力
```text
a
```

出力
```text
vowel
```

a は母音です。

## コード

```python
c = input()
print("vowel" if c in "aiueo" else "consonant")
```

計算量：O(1)

## 間違えやすいところ

- `c == "a" or "e" or …` という書き方は、いつも正しくなってしまい、間違いです。

## 覚えておきたいこと

「どれかと同じか」は、`in` で調べる。
