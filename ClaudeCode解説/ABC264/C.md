# ABC264 C - Matrix Reducing

[問題ページ](https://atcoder.jp/contests/abc264/tasks/abc264_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残す行と列を全部試す**

## 問題の要約

行列 A から、行と列をいくつか取り除いて、行列 B にできるか判定してください。

- 縦横 ≤ 10

## 考え方

「取り除く行と列」を選ぶ代わりに、「**残す行と列**」を選びます。残すのは、行が H2 本、列が W2 本でなければなりません。

選び方は、行が最大 `C(10, 5)` = 252通り、列も252通りなので、合わせて約6万通りです。1つずつ、全部の値が B と同じかを調べます。

違う値が見つかったらすぐにやめれば、十分速いです。

## 小さい例で確認

入力
```text
3 3
1 2 3
4 5 6
7 8 9
2 2
1 3
7 9
```

出力
```text
Yes
```

2行目と2列目を取り除きます。

## コード

```python
from itertools import combinations

H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
h, w = map(int, input().split())
B = [list(map(int, input().split())) for _ in range(h)]
ok = False
for rows in combinations(range(H), h):
    for cols in combinations(range(W), w):
        if all(A[r][c] == B[i][j] for i, r in enumerate(rows) for j, c in enumerate(cols)):
            ok = True
print("Yes" if ok else "No")
```

計算量：O(C(H, h) × C(W, w) × hw)

## 間違えやすいところ

- 残した行や列の順番は変えられません。

## 覚えておきたいこと

縦横が10以下なら、**残す行と列の組み合わせを全部**試せる。
