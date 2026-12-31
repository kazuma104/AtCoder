# ABC411 A - Required Length

[問題ページ](https://atcoder.jp/contests/abc411/tasks/abc411_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さをくらべる**

## 問題の要約

文字列 P の長さが L 以上なら `Yes`、違えば `No` を出力してください。

## 考え方

`len(P) >= L` を調べます。

## 小さい例で確認

入力
```text
chokudai
5
```

出力
```text
Yes
```

8 文字です。

## コード

```python
P = input()
L = int(input())
print("Yes" if len(P) >= L else "No")
```

計算量：O(1)

## 間違えやすいところ

- ちょうど L 文字も `Yes` です。

## 覚えておきたいこと

長さは `len`。
