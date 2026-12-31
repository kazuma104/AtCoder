# ABC374 B - Unvarnished Report

[問題ページ](https://atcoder.jp/contests/abc374/tasks/abc374_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最初の違う場所**

## 問題の要約

文字列 S と T が同じなら 0 を、違うなら、最初に違うのが何文字目かを出力してください（片方にしかない文字も違うとみなす）。

## 考え方

短い方の後ろに空白をつけて長さをそろえると、普通に 1 文字ずつくらべられます。

## 小さい例で確認

入力
```text
abcde
abedc
```

出力
```text
3
```

c と e が違います。

## コード

```python
S = input()
T = input()
n = max(len(S), len(T))
S = S.ljust(n)
T = T.ljust(n)
ans = 0
for i in range(n):
    if S[i] != T[i]:
        ans = i + 1
        break
print(ans)
```

計算量：O(長さ)

## 間違えやすいところ

- 片方が、もう片方の途中までと同じ場合を忘れやすいです。

## 覚えておきたいこと

長さの違うものは、**そろえてから**くらべる。
