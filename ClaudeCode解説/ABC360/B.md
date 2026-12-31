# ABC360 B - Vertical Reading

[問題ページ](https://atcoder.jp/contests/abc360/tasks/abc360_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：何文字かおきに読む**

## 問題の要約

文字列 S を w 文字ずつに切り、それぞれの c 文字目をつなげます（短くて c 文字目がないものはとばす）。それが T と同じになる `1 ≤ c ≤ w < |S|` があれば `Yes`、なければ `No` を出力してください。

- |S| ≤ 100

## 考え方

w 文字ずつに切って c 文字目を読むことは、**c 文字目から w 文字おきに読む**ことと同じです。Python では `S[c − 1::w]` と書けます。

c と w の組は多くても約 5000 通りなので、全部試します。

## 小さい例で確認

入力
```text
atcoder toe
```

出力
```text
Yes
```

w = 2, c = 2 です。`at/co/de/r` と切り、2 文字目の t, o, e を読みます。

## コード

```python
S, T = input().split()
n = len(S)
ok = any(S[c - 1::w] == T for w in range(1, n) for c in range(1, w + 1))
print("Yes" if ok else "No")
```

計算量：O(|S|³)

## 間違えやすいところ

- w = |S| は使えないことに気をつけます。

## 覚えておきたいこと

とびとびに読むのは `[始まり::間かく]`。
