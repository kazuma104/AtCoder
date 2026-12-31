# ABC103 B - String Rotation

[問題ページ](https://atcoder.jp/contests/abc103/tasks/abc103_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つつなげて探す**

## 問題の要約

文字列 S の最後の文字を先頭に動かす操作を何回でもできます。S を T にできるなら `Yes`、できないなら `No` を出力してください。

- |S| = |T| ≤ 100

## 考え方

S を回してできる文字列は、`S + S`（S を 2 つつなげたもの）の中に、全部入っています。例えば `abc` なら `abcabc` の中に、`abc`, `bca`, `cab` があります。

長さが同じなので、T が `S + S` に含まれるかを調べれば十分です。

## 小さい例で確認

入力
```text
kyoto
tokyo
```

出力
```text
Yes
```

`kyotokyoto` の中に `tokyo` があります。

## コード

```python
S = input()
T = input()
print("Yes" if T in S + S else "No")
```

計算量：O(|S|²)

## 間違えやすいところ

- 1 回も動かさなくてもかまいません。

## 覚えておきたいこと

回転は、**2 つつなげた中**から探す。
