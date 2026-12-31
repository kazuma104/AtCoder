# ABC132 A - Fifty-Fifty

[問題ページ](https://atcoder.jp/contests/abc132/tasks/abc132_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えて2つずつか見る**

## 問題の要約

4 文字の文字列 S が、ちょうど 2 種類の文字を 2 回ずつ含むなら `Yes`、違うなら `No` を出力してください。

## 考え方

並べ替えると、条件に合うものは `AABB` の形になります。1 と 2 文字目、3 と 4 文字目が同じで、2 と 3 文字目が違うかを調べます。

## 小さい例で確認

入力
```text
ASSA
```

出力
```text
Yes
```

並べ替えると AASS です。

## コード

```python
a, b, c, d = sorted(input())
print("Yes" if a == b and c == d and b != c else "No")
```

計算量：O(1)

## 間違えやすいところ

- `AAAA` は 1 種類なので `No` です。

## 覚えておきたいこと

並べ替えると、**調べる形が 1 つに決まる**。
