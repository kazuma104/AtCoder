# ABC298 A - Job Interview

[問題ページ](https://atcoder.jp/contests/abc298/tasks/abc298_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：あるかないかを調べる**

## 問題の要約

面接の評価の文字列 S（`o` 良、`-` 可、`x` 不可）があります。`o` が 1 つ以上あり、`x` が 1 つもなければ `Yes`、違えば `No` を出力してください。

## 考え方

`in` と `not in` で、2 つの条件を調べます。

## 小さい例で確認

入力
```text
4
oo--
```

出力
```text
Yes
```

o があり、x がありません。

## コード

```python
N = int(input())
S = input()
print("Yes" if "o" in S and "x" not in S else "No")
```

計算量：O(N)

## 間違えやすいところ

- 全部 `-` のときは不合格です。

## 覚えておきたいこと

条件は**そのまま言葉の通り**に書く。
