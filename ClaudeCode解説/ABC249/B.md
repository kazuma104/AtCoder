# ABC249 B - Perfect String

[問題ページ](https://atcoder.jp/contests/abc249/tasks/abc249_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの条件**

## 問題の要約

英字の文字列 S が、「大文字がある」「小文字がある」「全部の文字が違う」を全部満たすなら `Yes`、違えば `No` を出力してください。

## 考え方

3 つの条件をそれぞれ調べます。

- `any(c.isupper() for c in S)`
- `any(c.islower() for c in S)`
- `len(set(S)) == len(S)`

## 小さい例で確認

入力
```text
AtCoder
```

出力
```text
Yes
```

3 つとも成り立ちます。

## コード

```python
S = input()
ok = (any(c.isupper() for c in S)
      and any(c.islower() for c in S)
      and len(set(S)) == len(S))
print("Yes" if ok else "No")
```

計算量：O(|S|)

## 間違えやすいところ

- `A` と `a` は違う文字です。

## 覚えておきたいこと

「〜がある」は `any`。
