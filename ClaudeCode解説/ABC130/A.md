# ABC130 A - Rounding

[問題ページ](https://atcoder.jp/contests/abc130/tasks/abc130_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：未満か以上か**

## 問題の要約

X が A 未満なら 0、A 以上なら 10 を出力してください。

## 考え方

そのまま条件で分けます。

## 小さい例で確認

入力
```text
3 5
```

出力
```text
0
```

3 は 5 未満です。

## コード

```python
X, A = map(int, input().split())
print(0 if X < A else 10)
```

計算量：O(1)

## 間違えやすいところ

- X = A のときは 10 です。

## 覚えておきたいこと

「未満」と「以上」は、ちょうど反対。
