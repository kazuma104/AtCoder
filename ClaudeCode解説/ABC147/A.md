# ABC147 A - Blackjack

[問題ページ](https://atcoder.jp/contests/abc147/tasks/abc147_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：合計で分ける**

## 問題の要約

3 つの整数の合計が 22 以上なら `bust`、21 以下なら `win` を出力してください。

## 考え方

合計を計算して、21 以下かどうかで分けます。

## 小さい例で確認

入力
```text
5 7 9
```

出力
```text
win
```

合計は 21 です。

## コード

```python
print("win" if sum(map(int, input().split())) <= 21 else "bust")
```

計算量：O(1)

## 間違えやすいところ

- ちょうど 21 は `win` です。

## 覚えておきたいこと

合計は `sum`。
