# ABC461 B - The Honest Woodcutters

[問題ページ](https://atcoder.jp/contests/abc461/tasks/abc461_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：対応がたがいに合っているか**

## 問題の要約

木こり i は「自分の斧は A_i だ」と言っています。本当は、斧 i の持ち主は木こり B_i です。全員が本当のことを言っていれば `Yes`、違えば `No` を出力してください。

## 考え方

木こり i の言う斧 A_i の、本当の持ち主は `B[A_i]` です。それが i なら本当です。全員について調べます。

## 小さい例で確認

入力
```text
3
2 3 1
3 1 2
```

出力
```text
Yes
```

木こり 1 の斧は 2 で、斧 2 の持ち主は 1 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
print("Yes" if all(B[A[i] - 1] == i + 1 for i in range(N)) else "No")
```

計算量：O(N)

## 間違えやすいところ

- A と B が同じかをくらべるのではありません。

## 覚えておきたいこと

逆の対応は、**行ってもどると自分**になる。
