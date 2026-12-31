# ABC377 A - Rearranging ABC

[問題ページ](https://atcoder.jp/contests/abc377/tasks/abc377_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えてくらべる**

## 問題の要約

3 文字の文字列を並べ替えて `ABC` にできるなら `Yes`、できないなら `No` を出力してください。

## 考え方

小さい順に並べたものが A, B, C かを調べます。

## 小さい例で確認

入力
```text
CBA
```

出力
```text
Yes
```

並べ替えると ABC です。

## コード

```python
print("Yes" if sorted(input()) == ["A", "B", "C"] else "No")
```

計算量：O(1)

## 間違えやすいところ

- `sorted` の結果はリストなので、文字列とそのままくらべると違うものになります。

## 覚えておきたいこと

並べ替えて同じかは、**両方を並べてくらべる**。
