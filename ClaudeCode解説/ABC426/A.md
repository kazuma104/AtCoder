# ABC426 A - OS Versions

[問題ページ](https://atcoder.jp/contests/abc426/tasks/abc426_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順番を番号にする**

## 問題の要約

OS の名前は、古い順に Ocelot, Serval, Lynx です。X が Y と同じか、より新しいなら `Yes`、違えば `No` を出力してください。

## 考え方

古い順にリストに並べ、何番目かをくらべます。

## 小さい例で確認

入力
```text
Serval Ocelot
```

出力
```text
Yes
```

Serval の方が新しいです。

## コード

```python
V = ["Ocelot", "Serval", "Lynx"]
X, Y = input().split()
print("Yes" if V.index(X) >= V.index(Y) else "No")
```

計算量：O(1)

## 間違えやすいところ

- 辞書順ではなく、決められた順です。

## 覚えておきたいこと

決まった順番は、**リストの場所**でくらべる。
