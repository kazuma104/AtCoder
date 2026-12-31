# ABC412 B - Precondition

[問題ページ](https://atcoder.jp/contests/abc412/tasks/abc412_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大文字の前の文字を調べる**

## 問題の要約

文字列 S の、先頭でない大文字のすぐ前の文字が、全部 T に含まれるなら `Yes`、違えば `No` を出力してください。

## 考え方

2 文字目から順に見て、大文字なら、1 つ前の文字が T にあるかを調べます。

## 小さい例で確認

入力
```text
AtCoder
Total
```

出力
```text
Yes
```

C の前の t は、T に含まれます。

## コード

```python
S = input()
T = input()
ok = all(S[i - 1] in T for i in range(1, len(S)) if S[i].isupper())
print("Yes" if ok else "No")
```

計算量：O(|S| × |T|)

## 間違えやすいところ

- 先頭の大文字は、前の文字がないので調べません。

## 覚えておきたいこと

1 つ前を見るときは、**1 番目を除いて**始める。
