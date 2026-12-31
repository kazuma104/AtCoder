# ABC061 A - Between Two Integers

[問題ページ](https://atcoder.jp/contests/abc061/tasks/abc061_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：範囲に入っているか**

## 問題の要約

整数 C が A 以上 B 以下なら `Yes`、そうでなければ `No` を出力してください。

## 考え方

Python では、`A <= C <= B` と続けて書けます。

## 小さい例で確認

入力
```text
1 3 2
```

出力
```text
Yes
```

2 は、1 以上 3 以下です。

## コード

```python
A, B, C = map(int, input().split())
print("Yes" if A <= C <= B else "No")
```

計算量：O(1)

## 間違えやすいところ

- A が B より大きいこともあります。そのときは必ず `No` です。

## 覚えておきたいこと

範囲の条件は、**1 つの式で続けて**書ける。
