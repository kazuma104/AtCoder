# ABC192 B - uNrEaDaBlE sTrInG

[問題ページ](https://atcoder.jp/contests/abc192/tasks/abc192_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1つおきに調べる**

## 問題の要約

文字列 S の、奇数番目が全部小文字、偶数番目が全部大文字なら `Yes`、違えば `No` を出力してください。

## 考え方

0 から数えると、偶数の場所が小文字、奇数の場所が大文字です。場所ごとに調べます。

## 小さい例で確認

入力
```text
dIfFiCuLt
```

出力
```text
Yes
```

小文字と大文字が交互です。

## コード

```python
S = input()
ok = all(c.islower() if i % 2 == 0 else c.isupper() for i, c in enumerate(S))
print("Yes" if ok else "No")
```

計算量：O(|S|)

## 間違えやすいところ

- `S[1::2].isupper()` は、1 文字の S では空の文字列になり、`False` を返すので注意します。

## 覚えておきたいこと

場所と文字を一緒に使うのは `enumerate`。
