# ABC173 B - Judge Status Summary

[問題ページ](https://atcoder.jp/contests/abc173/tasks/abc173_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：種類ごとに数えて、形をそろえる**

## 問題の要約

N 個の結果（AC, WA, TLE, RE）があります。それぞれの個数を `AC x 個数` の形で、この順に出力してください。

## 考え方

全部をリストに入れ、種類ごとに `count` で数えます。順番の決まったリストでくり返せば、出力の順番もそろいます。

## 小さい例で確認

入力
```text
3
AC
TLE
AC
```

出力
```text
AC x 2
WA x 0
TLE x 1
RE x 0
```

0 個のものも出力します。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
for r in ["AC", "WA", "TLE", "RE"]:
    print(r, "x", S.count(r))
```

計算量：O(N)

## 間違えやすいところ

- 間の文字は、掛け算の記号ではなく小文字の `x` です。

## 覚えておきたいこと

`print(a, "x", b)` で、間に空白が入る。
