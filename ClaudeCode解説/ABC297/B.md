# ABC297 B - chess960

[問題ページ](https://atcoder.jp/contests/abc297/tasks/abc297_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：場所を調べて条件を確かめる**

## 問題の要約

8 文字の文字列に、K と Q が 1 つずつ、R, B, N が 2 つずつあります。次を両方満たすなら `Yes`、違えば `No` を出力してください。

- 2 つの B の場所の、偶数・奇数が違う
- K が 2 つの R の間にある

## 考え方

`find` で左の場所、`rfind` で右の場所が分かります。

- B：場所の和が奇数なら、偶数・奇数が違う
- K：`左の R < K < 右の R`

## 小さい例で確認

入力
```text
RNBQKBNR
```

出力
```text
Yes
```

B は 3 と 6 文字目、K は R の間です。

## コード

```python
S = input()
b = (S.find("B") + S.rfind("B")) % 2 == 1
k = S.find("R") < S.find("K") < S.rfind("R")
print("Yes" if b and k else "No")
```

計算量：O(1)

## 間違えやすいところ

- 両方の条件が必要です。

## 覚えておきたいこと

2 つある文字の場所は `find` と `rfind`。
