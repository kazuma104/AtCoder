# ABC071 B - Not Found

[問題ページ](https://atcoder.jp/contests/abc071/tasks/abc071_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：a から順に探す**

## 問題の要約

文字列 S に出てこない英小文字のうち、アルファベット順で一番早いものを出力してください。全部出てくるなら `None` を出力します。

- |S| ≤ 10^5

## 考え方

a から z まで順に、S に含まれるかを調べます。最初に見つかった「含まれない文字」が答えです。

## 小さい例で確認

入力
```text
atcoderregularcontest
```

出力
```text
b
```

a はありますが、b はありません。

## コード

```python
S = input()
ans = "None"
for c in "abcdefghijklmnopqrstuvwxyz":
    if c not in S:
        ans = c
        break
print(ans)
```

計算量：O(26 × |S|)

## 間違えやすいところ

- 見つかったら `break` で止めないと、一番最後のものになってしまいます。

## 覚えておきたいこと

一番小さいものは、**小さい方から調べて最初に見つかったもの**。
