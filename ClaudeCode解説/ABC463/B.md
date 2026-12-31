# ABC463 B - Train Reservation

[問題ページ](https://atcoder.jp/contests/abc463/tasks/abc463_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：決まった列だけ調べる**

## 問題の要約

N 本の列車の、A〜E 列の空席（`o`）と満席（`x`）があります。X 列に空席のある列車が 1 本でもあれば `Yes`、なければ `No` を出力してください。

## 考え方

X が何番目の列かを `"ABCDE".index(X)` で求め、全部の列車のその場所を調べます。

## 小さい例で確認

入力
```text
2 C
xxxoo
ooxoo
```

出力
```text
No
```

どちらも 3 文字目は x です。

## コード

```python
N, X = input().split()
j = "ABCDE".index(X)
print("Yes" if any([input()[j] == "o" for _ in range(int(N))]) else "No")
```

計算量：O(N)

## 間違えやすいところ

- ほかの列の空席は関係ありません。

## 覚えておきたいこと

文字から番号へは `index`。
