# ABC215 C - One More aab aba baa

[問題ページ](https://atcoder.jp/contests/abc215/tasks/abc215_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えを全部作る**

## 問題の要約

S の文字を並べ替えてできる文字列を、辞書順に並べたときの K 番目を答えてください。

- |S| ≤ 8

## 考え方

並べ替えは最大でも `8!` = 40320 通りなので、全部作ります。

同じ文字があると、同じ文字列が何度もできます。**集合（set）**に入れて重なりをなくし、並べ替えて K 番目を見ます。

## 小さい例で確認

入力
```text
aab 2
```

出力
```text
aba
```

aab, aba, baa の2番目です。

## コード

```python
from itertools import permutations

S, K = input().split()
words = sorted(set(permutations(S)))
print("".join(words[int(K) - 1]))
```

計算量：O(|S|! × log)

## 間違えやすいところ

- 重なりをなくさないと、番号がずれます。

## 覚えておきたいこと

8文字以下なら、**並べ替えを全部作れる**。
