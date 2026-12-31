# ABC306 A - Echo

[問題ページ](https://atcoder.jp/contests/abc306/tasks/abc306_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2文字ずつに増やす**

## 問題の要約

文字列の、それぞれの文字を 2 つずつ続けて出力してください。

## 考え方

1 文字 c を `c * 2` にして、つなげます。

## 小さい例で確認

入力
```text
8
beginner
```

出力
```text
bbeeggiinnnneerr
```

b → bb、e → ee です。

## コード

```python
N = int(input())
print("".join(c * 2 for c in input()))
```

計算量：O(N)

## 間違えやすいところ

- 文字列全体を 2 回くり返すのとは違います。

## 覚えておきたいこと

文字も `* 回数` でくり返せる。
