# ABC348 A - Penalty Kick

[問題ページ](https://atcoder.jp/contests/abc348/tasks/abc348_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3の倍数だけ変える**

## 問題の要約

N 文字の文字列を、3 の倍数番目は `x`、ほかは `o` にして出力してください。

## 考え方

1 から N まで順に、3 で割った余りを調べます。

## 小さい例で確認

入力
```text
7
```

出力
```text
ooxooxo
```

3 と 6 番目が x です。

## コード

```python
N = int(input())
print("".join("x" if i % 3 == 0 else "o" for i in range(1, N + 1)))
```

計算量：O(N)

## 間違えやすいところ

- 番号は 1 から数えます。

## 覚えておきたいこと

決まった間かくの処理は**余り**。
