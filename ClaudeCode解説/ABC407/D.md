# ABC407 D - Domino Covering XOR

[問題ページ](https://atcoder.jp/contests/abc407/tasks/abc407_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ドミノの置き方を全部試す**

## 問題の要約

H×W のマスに数が書かれています。ドミノ（隣り合う2マス）を重ならないように好きなだけ置き、置かれていないマスの数の XOR を最大にしてください。

- H×W ≤ 20

## 考え方

左上から順に1マスずつ見て、次の3つを試します（**深さ優先探索**）。

- 何も置かない
- 右のマスと合わせて、横に置く
- 下のマスと合わせて、縦に置く

先に全部の XOR を計算しておき、ドミノを置いたら、その2マスの数をもう一度 XOR します。同じ数を2回 XOR すると消えるので、「置かれていないマスだけの XOR」になります。

20 マスなら、置き方は数十万通りしかないので、全部試せます。

## 小さい例で確認

入力
```text
2 2
1 2
3 4
```

出力
```text
7
```

全部の XOR は 4 です。1 と 2 の上に置くと 3 ^ 4 = 7 になります。

## コード

```python
H, W = map(int, input().split())
A = []
for _ in range(H):
    A += list(map(int, input().split()))
total = 0
for a in A:
    total ^= a
best = 0


def dfs(i, used, value):  # used は、もう置かれているマスの集合
    global best
    if i == H * W:
        best = max(best, value)
        return
    dfs(i + 1, used, value)
    if used >> i & 1:
        return
    if i % W < W - 1 and not used >> (i + 1) & 1:
        dfs(i + 1, used | 1 << (i + 1), value ^ A[i] ^ A[i + 1])
    if i + W < H * W:
        dfs(i + 1, used | 1 << (i + W), value ^ A[i] ^ A[i + W])


dfs(0, 0, total)
print(best)
```

計算量：O(置き方の数 × HW)

## 間違えやすいところ

- 右はしのマスから横に置くと、次の行にはみ出してしまいます。

## 覚えておきたいこと

マスが 20 個くらいなら、**ドミノの置き方は全部試せる**。
