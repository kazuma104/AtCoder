# ABC441 A - Black Square

[問題ページ](https://atcoder.jp/contests/abc441/tasks/abc441_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：縦と横の範囲**

## 問題の要約

マス (P, Q) を左上とする 100×100 の部分が黒いです。(X, Y) が黒なら `Yes`、違えば `No` を出力してください。

## 考え方

縦が `P ≤ X < P + 100`、横が `Q ≤ Y < Q + 100` のときです。

## 小さい例で確認

入力
```text
1 1
100 101
```

出力
```text
No
```

横が 1 マス外です。

## コード

```python
P, Q = map(int, input().split())
X, Y = map(int, input().split())
print("Yes" if P <= X < P + 100 and Q <= Y < Q + 100 else "No")
```

計算量：O(1)

## 間違えやすいところ

- P + 100 行目は、もう外です。

## 覚えておきたいこと

長さ L の範囲は `始まり <= x < 始まり + L`。
