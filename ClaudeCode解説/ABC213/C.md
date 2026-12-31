# ABC213 C - Reorder Cards

[問題ページ](https://atcoder.jp/contests/abc213/tasks/abc213_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：座標圧縮**

## 問題の要約

格子のカードのうち N 枚に数が書かれています。数のない行と列を全部取り除いたとき、それぞれのカードはどこに移りますか。

- H, W ≤ 10^9、N ≤ 10^5

## 考え方

行と列は、関係なく別々に考えられます。

カードの新しい行は、「数の書かれたカードがある行のうち、**自分の行が上から何番目か**」です。

出てくる行の番号を、重なりをなくして小さい順に並べ、1, 2, 3, ... と番号を付け直します。これを**座標圧縮**といいます。

## 小さい例で確認

入力
```text
4 5 2
3 2
2 5
```

出力
```text
2 1
1 2
```

行は 2, 3 → 1, 2、列は 2, 5 → 1, 2 になります。

## コード

```python
import sys
input = sys.stdin.readline

H, W, N = map(int, input().split())
A, B = [], []
for _ in range(N):
    a, b = map(int, input().split())
    A.append(a)
    B.append(b)
row = {a: i for i, a in enumerate(sorted(set(A)), 1)}
col = {b: i for i, b in enumerate(sorted(set(B)), 1)}
for a, b in zip(A, B):
    print(row[a], col[b])
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ行にカードが何枚もあるので、`set` で重なりをなくしてから番号を付けます。

## 覚えておきたいこと

「何番目か」だけが大事なら、**座標圧縮**。
