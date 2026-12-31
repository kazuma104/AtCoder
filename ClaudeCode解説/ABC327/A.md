# ABC327 A - ab

[問題ページ](https://atcoder.jp/contests/abc327/tasks/abc327_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ab か ba を探す**

## 問題の要約

文字列の中に、a と b がとなり合う場所があれば `Yes`、なければ `No` を出力してください。

## 考え方

`ab` か `ba` のどちらかが含まれるかを調べます。

## 小さい例で確認

入力
```text
3
abc
```

出力
```text
Yes
```

先頭が ab です。

## コード

```python
N = int(input())
S = input()
print("Yes" if "ab" in S or "ba" in S else "No")
```

計算量：O(N)

## 間違えやすいところ

- 順番はどちらでもよいので、2 つとも調べます。

## 覚えておきたいこと

となり合う 2 文字は、**2 文字の文字列**として探す。
