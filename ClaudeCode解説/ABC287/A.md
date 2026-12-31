# ABC287 A - Majority

[問題ページ](https://atcoder.jp/contests/abc287/tasks/abc287_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：過半数**

## 問題の要約

N 人（奇数）が、賛成 `For` か反対 `Against` を表しています。賛成が半分より多いなら `Yes`、違えば `No` を出力してください。

## 考え方

賛成の人数を数え、2 倍が N より大きいかを調べます。

## 小さい例で確認

入力
```text
3
For
Against
For
```

出力
```text
Yes
```

2 人が賛成です。

## コード

```python
N = int(input())
c = sum(input() == "For" for _ in range(N))
print("Yes" if c * 2 > N else "No")
```

計算量：O(N)

## 間違えやすいところ

- N は奇数なので、同じ人数になることはありません。

## 覚えておきたいこと

過半数は **2 倍してくらべる**。
