# ABC216 B - Same Name

[問題ページ](https://atcoder.jp/contests/abc216/tasks/abc216_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ごと集合に入れる**

## 問題の要約

N 人の姓と名があります。同姓同名の 2 人がいるなら `Yes`、いないなら `No` を出力してください。

## 考え方

1 行（姓と名の間に空白がある形）を、そのまま 1 つの文字列として集合に入れます。個数が N より少なければ、同じ人がいます。

## 小さい例で確認

入力
```text
3
tanaka taro
sato hanako
tanaka taro
```

出力
```text
Yes
```

1 人目と 3 人目が同じです。

## コード

```python
N = int(input())
print("Yes" if len({input() for _ in range(N)}) < N else "No")
```

計算量：O(N)

## 間違えやすいところ

- 姓と名を空白なしでつなげると、`ab c` と `a bc` が同じになってしまいます。

## 覚えておきたいこと

重なりがあるかは、**集合の大きさ**で分かる。
