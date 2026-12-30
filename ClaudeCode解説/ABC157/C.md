# ABC157 C - Guess The Number

[問題ページ](https://atcoder.jp/contests/abc157/tasks/abc157_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部試す**

## 問題の要約

N 桁（N ≤ 3）の整数で、「左から s 番目の数字は c」という条件を全部満たす最小のものを求めてください（なければ −1）。

## 考え方

3桁以下の数は、0 から 999 までしかありません。**小さい順に全部試す**のが一番確実です。

文字列に直して、桁数が N であることと、条件の全部を確認します。0 は1桁として扱われ、`str(0)` も1文字なので、特別な処理はいりません。

## 小さい例で確認

入力
```text
3 2
1 7
3 2
```

出力
```text
702
```

7?2 の形で最小は 702 です。

## コード

```python
N, M = map(int, input().split())
rules = [input().split() for _ in range(M)]

answer = -1
for x in range(1000):
    s = str(x)
    if len(s) == N and all(s[int(p) - 1] == c for p, c in rules):
        answer = x
        break
print(answer)
```

計算量：O(1000 × M)

## 間違えやすいところ

- 桁を1つずつ埋める方法では、先頭の 0 や、N = 1 のときの 0 を間違えやすいです。

## 覚えておきたいこと

答えの候補が少ないなら、**候補を全部試す**と間違いにくい。
