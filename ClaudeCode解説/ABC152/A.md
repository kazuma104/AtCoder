# ABC152 A - AC or WA

[問題ページ](https://atcoder.jp/contests/abc152/tasks/abc152_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部正解か**

## 問題の要約

N 個のテストのうち M 個に正解しました。全部正解なら `Yes`、そうでなければ `No` を出力してください。

## 考え方

`N == M` かを調べます。

## 小さい例で確認

入力
```text
3 3
```

出力
```text
Yes
```

全部正解です。

## コード

```python
N, M = map(int, input().split())
print("Yes" if N == M else "No")
```

計算量：O(1)

## 間違えやすいところ

- 代入の `=` ではなく、比較の `==` です。

## 覚えておきたいこと

等しいかは `==`。
