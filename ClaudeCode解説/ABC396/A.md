# ABC396 A - Triple Four

[問題ページ](https://atcoder.jp/contests/abc396/tasks/abc396_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つ続けて同じか**

## 問題の要約

列の中に、同じ値が 3 つ以上続くところがあれば `Yes`、なければ `No` を出力してください。

## 考え方

続いた 3 つを、全部の場所で調べます。

## 小さい例で確認

入力
```text
5
1 4 4 4 2
```

出力
```text
Yes
```

4 が 3 つ続きます。

## コード

```python
N = int(input())
A = input().split()
print("Yes" if any(A[i] == A[i + 1] == A[i + 2] for i in range(N - 2)) else "No")
```

計算量：O(N)

## 間違えやすいところ

- 離れたところに 3 つあってもだめです。

## 覚えておきたいこと

`a == b == c` と続けて書ける。
