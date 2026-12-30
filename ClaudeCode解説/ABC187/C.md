# ABC187 C - 1-SAT

[問題ページ](https://atcoder.jp/contests/abc187/tasks/abc187_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：集合で探す**

## 問題の要約

文字列が N 個あります。「そのまま」と「先頭に ! を付けたもの」の両方が入っている文字列を1つ見つけてください（なければ satisfiable）。

- N ≤ 2×10^5

## 考え方

全部の文字列を**集合（set）**に入れます。`!` の付いていない文字列 s について、`!` + s が集合にあるかを調べます。

集合なら、1回調べるのに O(1) しかかかりません。

## 小さい例で確認

入力
```text
3
a
b
!a
```

出力
```text
a
```

a と !a があります。

## コード

```python
N = int(input())
S = {input() for _ in range(N)}
answer = "satisfiable"
for s in S:
    if "!" + s in S:
        answer = s
        break
print(answer)
```

計算量：O(N)

## 間違えやすいところ

- リストで探すと1回に O(N) かかり、間に合いません。

## 覚えておきたいこと

「入っているか」を何度も調べるなら、**集合**を使う。
