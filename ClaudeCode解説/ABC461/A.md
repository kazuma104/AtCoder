# ABC461 A - Armor

[問題ページ](https://atcoder.jp/contests/abc461/tasks/abc461_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：D 以下なら防ぐ**

## 問題の要約

威力 D 以下の攻撃を防ぐ鎧が、威力 A の攻撃を防ぐなら `Yes`、防がないなら `No` を出力してください。

## 考え方

`A ≤ D` を調べます。

## 小さい例で確認

入力
```text
5 5
```

出力
```text
Yes
```

ちょうど D も防ぎます。

## コード

```python
A, D = map(int, input().split())
print("Yes" if A <= D else "No")
```

計算量：O(1)

## 間違えやすいところ

- 入力は A、D の順です。

## 覚えておきたいこと

「以下」は `<=`。
