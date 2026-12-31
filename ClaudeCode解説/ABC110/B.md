# ABC110 B - 1 Dimensional World's Tale

[問題ページ](https://atcoder.jp/contests/abc110/tasks/abc110_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部より大きく、全部以下**

## 問題の要約

整数 Z で、`X < Z ≤ Y`、全部の x_i が Z より小さい、全部の y_i が Z 以上、を満たすものがあれば `No War`、なければ `War` を出力してください。

## 考え方

Z は「X と全部の x_i」より大きく、「Y と全部の y_i」以下でなければなりません。

だから、`（X と x_i の最大） < （Y と y_i の最小）` なら、右側の最小の値を Z にすればよいです。

## 小さい例で確認

入力
```text
3 2 10 20
8 15 13
16 22
```

出力
```text
No War
```

最大は 15、最小は 16 なので、Z = 16 です。

## コード

```python
N, M, X, Y = map(int, input().split())
x = list(map(int, input().split()))
y = list(map(int, input().split()))
print("No War" if max(x + [X]) < min(y + [Y]) else "War")
```

計算量：O(N + M)

## 間違えやすいところ

- X と Y も、条件に入れます。

## 覚えておきたいこと

「全部より大きい」は**最大より大きい**、「全部以下」は**最小以下**。
