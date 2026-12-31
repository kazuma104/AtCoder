# ABC384 A - aaaadaa

[問題ページ](https://atcoder.jp/contests/abc384/tasks/abc384_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：違う文字だけ変える**

## 問題の要約

文字列 S の、c1 でない文字を全部 c2 に変えて出力してください。

## 考え方

1 文字ずつ、c1 ならそのまま、違えば c2 にします。

## 小さい例で確認

入力
```text
3 b g
abc
```

出力
```text
gbg
```

b 以外が g になります。

## コード

```python
N, a, b = input().split()
print("".join(c if c == a else b for c in input()))
```

計算量：O(N)

## 間違えやすいところ

- c1 を c2 に変えるのではありません。逆です。

## 覚えておきたいこと

1 文字ずつの変換は `join` と条件式。
