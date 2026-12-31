# ABC054 B - Template Matching

[問題ページ](https://atcoder.jp/contests/abc054/tasks/abc054_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重ねる場所を全部試す**

## 問題の要約

N×N の画像 A と、M×M の画像 B（`#` と `.`）があります。A のどこかに B がそのまま含まれるなら `Yes`、そうでなければ `No` を出力してください。

- M ≤ N ≤ 50

## 考え方

B の左上を、A のどこに置くかを全部試します。左上は、縦も横も 0 から N − M までです。

場所 (i, j) を決めたら、B のどの行 k についても、A の i + k 行目の、j から M 文字分が B の行と同じかを調べます。全部同じなら見つかりです。

## 小さい例で確認

入力
```text
3 2
#.#
.#.
#.#
#.
.#
```

出力
```text
Yes
```

A の左上の 2×2 が B と同じです。

## コード

```python
N, M = map(int, input().split())
A = [input() for _ in range(N)]
B = [input() for _ in range(M)]
found = False
for i in range(N - M + 1):
    for j in range(N - M + 1):
        if all(A[i + k][j:j + M] == B[k] for k in range(M)):
            found = True
print("Yes" if found else "No")
```

計算量：O((N−M+1)² M²)

## 間違えやすいところ

- 場所は `N − M + 1` 通りです。1 を忘れると、はしを調べません。

## 覚えておきたいこと

小さい形を大きい形から探すときは、**左上の場所を全部試す**。
