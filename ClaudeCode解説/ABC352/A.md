# ABC352 A - AtCoder Line

[問題ページ](https://atcoder.jp/contests/abc352/tasks/abc352_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：間にあるか**

## 問題の要約

駅が 1〜N の順に並んでいます。駅 X から駅 Y へ電車で行くとき、駅 Z に止まるなら `Yes`、止まらないなら `No` を出力してください。

## 考え方

どちらの向きでも、X と Y の間の駅に止まります。Z が、小さい方より大きく、大きい方より小さいかを調べます。

## 小さい例で確認

入力
```text
7 6 1 3
```

出力
```text
Yes
```

6 から 1 の間に 3 があります。

## コード

```python
N, X, Y, Z = map(int, input().split())
print("Yes" if min(X, Y) < Z < max(X, Y) else "No")
```

計算量：O(1)

## 間違えやすいところ

- X の方が大きいこともあります。

## 覚えておきたいこと

向きが分からない範囲は **`min` と `max`**。
