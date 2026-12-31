# ABC436 A - o-padding

[問題ページ](https://atcoder.jp/contests/abc436/tasks/abc436_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前を o で埋める**

## 問題の要約

文字列 S の前に `o` を足して、長さを N にしてください。

## 考え方

足りない個数は `N − 長さ` です。`rjust(N, "o")` を使うと、右に寄せて前を埋めてくれます。

## 小さい例で確認

入力
```text
5
abc
```

出力
```text
ooabc
```

2 個足します。

## コード

```python
N = int(input())
print(input().rjust(N, "o"))
```

計算量：O(N)

## 間違えやすいところ

- 後ろではなく、前に足します。

## 覚えておきたいこと

前を埋めるのは `rjust`、後ろを埋めるのは `ljust`。
