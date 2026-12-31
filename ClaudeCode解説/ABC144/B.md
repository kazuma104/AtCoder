# ABC144 B - 81

[問題ページ](https://atcoder.jp/contests/abc144/tasks/abc144_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：九九を全部試す**

## 問題の要約

N を、1〜9 の 2 つの整数の積で表せるなら `Yes`、表せないなら `No` を出力してください。

## 考え方

組み合わせは 81 通りなので、全部試します。

## 小さい例で確認

入力
```text
10
```

出力
```text
Yes
```

2 × 5 です。

## コード

```python
N = int(input())
print("Yes" if any(a * b == N for a in range(1, 10) for b in range(1, 10)) else "No")
```

計算量：O(1)

## 間違えやすいところ

- `range(1, 10)` は 1〜9 です。

## 覚えておきたいこと

「1 つでもあるか」は `any`。
