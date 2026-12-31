# ABC445 A - Strong Word

[問題ページ](https://atcoder.jp/contests/abc445/tasks/abc445_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭と最後をくらべる**

## 問題の要約

文字列の先頭と最後の文字が同じなら `Yes`、違えば `No` を出力してください。

## 考え方

`S[0]` と `S[-1]` をくらべます。

## 小さい例で確認

入力
```text
strings
```

出力
```text
Yes
```

どちらも s です。

## コード

```python
S = input()
print("Yes" if S[0] == S[-1] else "No")
```

計算量：O(1)

## 間違えやすいところ

- 最後の文字は `S[len(S)]` ではありません。

## 覚えておきたいこと

最後は `[-1]`。
