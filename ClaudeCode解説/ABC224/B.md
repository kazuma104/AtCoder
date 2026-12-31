# ABC224 B - Mongeness

[問題ページ](https://atcoder.jp/contests/abc224/tasks/abc224_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：4つの場所の組を全部試す**

## 問題の要約

H×W の数の表があります。行 i1 < i2、列 j1 < j2 の全部の選び方で、`A[i1][j1] + A[i2][j2] ≤ A[i2][j1] + A[i1][j2]` が成り立つなら `Yes`、違えば `No` を出力してください。

- H, W ≤ 50

## 考え方

行の組は約 1225 通り、列の組も約 1225 通りなので、全部で約 150 万通りです。全部調べられます。

（実は、となり同士の行と列だけを調べても分かります。となり同士の式を足し合わせると、離れた場合の式になるからです。）

## 小さい例で確認

入力
```text
3 3
2 1 4
3 1 3
6 4 1
```

出力
```text
Yes
```

どの組でも成り立ちます。

## コード

```python
H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
ok = True
for i in range(H - 1):
    for j in range(W - 1):
        if A[i][j] + A[i + 1][j + 1] > A[i + 1][j] + A[i][j + 1]:
            ok = False
print("Yes" if ok else "No")
```

計算量：O(HW)（全部の組を調べると O(H²W²)）

## 間違えやすいところ

- このコードは、となり同士だけを調べる速い方法です。

## 覚えておきたいこと

全部の組の条件が、**となり同士の条件に減らせる**ことがある。
