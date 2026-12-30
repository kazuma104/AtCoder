# ABC232 D - Weak Takahashi

[問題ページ](https://atcoder.jp/contests/abc232/tasks/abc232_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行けるマスの一番遠い所**

## 問題の要約

マス目の左上から、右か下の空きマスへ進みます。止まるまでに通れるマスは、最大で何マスですか。

- H, W ≤ 100

## 考え方

右か下にしか進まないので、(i, j) に着いたときに通ったマスの数は、必ず `i + j + 1`（0から数えて）です。だから、**行けるマスの中で i + j が最大のもの**を探せばよいです。

(i, j) に行けるのは、空きマスで、上か左のマスに行けるときです。左上から順に計算します。

## 小さい例で確認

入力
```text
2 3
..#
#..
```

出力
```text
4
```

右、下、右と進んで4マスです。

## コード

```python
H, W = map(int, input().split())
grid = [input() for _ in range(H)]
reach = [[False] * W for _ in range(H)]
reach[0][0] = True
best = 1
for i in range(H):
    for j in range(W):
        if grid[i][j] == "#":
            continue
        if (i > 0 and reach[i - 1][j]) or (j > 0 and reach[i][j - 1]):
            reach[i][j] = True
        if reach[i][j]:
            best = max(best, i + j + 1)
print(best)
```

計算量：O(HW)

## 間違えやすいところ

- 空きマスでも、左上から行けないマスは数えません。

## 覚えておきたいこと

右と下だけの移動では、**歩数は場所だけで決まる**。
