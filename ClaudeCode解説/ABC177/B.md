# ABC177 B - Substring

[問題ページ](https://atcoder.jp/contests/abc177/tasks/abc177_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重ねる場所を全部試す**

## 問題の要約

文字列 S の何文字かを書きかえて、T が S の中に続いて現れるようにします。書きかえる文字数の最小を求めてください。

- 長さは 1000 以下

## 考え方

T を重ねる始まりの場所は `|S| − |T| + 1` 通りです。それぞれの場所で、違う文字の個数を数え、最小を取ります。計算は多くても約 25 万回です。

## 小さい例で確認

入力
```text
cabacc
abc
```

出力
```text
1
```

`aba` の最後を c に変えます。

## コード

```python
S = input()
T = input()
best = len(T)
for i in range(len(S) - len(T) + 1):
    best = min(best, sum(S[i + j] != T[j] for j in range(len(T))))
print(best)
```

計算量：O(|S| × |T|)

## 間違えやすいところ

- 場所の数の `+ 1` を忘れないようにします。

## 覚えておきたいこと

短い文字列を長い文字列に重ねるときは、**始まりの場所を全部試す**。
