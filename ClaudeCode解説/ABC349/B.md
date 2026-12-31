# ABC349 B - Commencement

[問題ページ](https://atcoder.jp/contests/abc349/tasks/abc349_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数の個数を数える**

## 問題の要約

文字列 S で、「ちょうど i 回出てくる文字」の種類が、どの i ≥ 1 でも 0 種類か 2 種類なら `Yes`、違えば `No` を出力してください。

## 考え方

1. `Counter(S)` で、文字ごとの個数を数える
2. その個数を、もう一度 `Counter` で数える（i 回出る文字が何種類あるか）
3. 全部が 2 かを調べる

## 小さい例で確認

入力
```text
commencement
```

出力
```text
Yes
```

1 回が 2 種類（o, t）、2 回が 2 種類（c, n）、3 回が 2 種類（e, m）です。

## コード

```python
from collections import Counter

c = Counter(Counter(input()).values())
print("Yes" if all(v == 2 for v in c.values()) else "No")
```

計算量：O(|S|)

## 間違えやすいところ

- 0 種類の i は、`Counter` に入らないので調べなくて済みます。

## 覚えておきたいこと

個数の分布は、**`Counter` を 2 回**使う。
