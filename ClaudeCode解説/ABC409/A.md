# ABC409 A - Conflict

[問題ページ](https://atcoder.jp/contests/abc409/tasks/abc409_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ場所が両方 o か**

## 問題の要約

2 人の欲しいもの（`o`）の文字列 T, A があります。2 人とも欲しい商品があれば `Yes`、なければ `No` を出力してください。

## 考え方

同じ場所が、両方とも `o` のところを探します。

## 小さい例で確認

入力
```text
4
oxoo
xoox
```

出力
```text
Yes
```

3 番目です。

## コード

```python
N = int(input())
T = input()
A = input()
print("Yes" if any(t == a == "o" for t, a in zip(T, A)) else "No")
```

計算量：O(N)

## 間違えやすいところ

- 両方 `x` で同じ場所は、数えません。

## 覚えておきたいこと

同じ場所の比較は `zip`。
