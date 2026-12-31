# ABC173 C - H and V

[問題ページ](https://atcoder.jp/contests/abc173/tasks/abc173_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列をbit全探索**

## 問題の要約

H×W のマス目から、行と列をいくつか選んで赤く塗ります。黒いマスがちょうど K 個残る選び方は何通りですか。

- H, W ≤ 6

## 考え方

行の選び方は `2^6 = 64` 通り、列の選び方も 64 通りです。全部で 4096 通りなので、全部試します。

それぞれについて、「選んでいない行」と「選んでいない列」が交わる黒いマスを数え、K 個かどうかを調べます。

## 小さい例で確認

入力
```text
1 2 1
##
```

出力
```text
2
```

どちらかの列だけを塗る2通りです。

## コード

```python
H, W, K = map(int, input().split())
c = [input() for _ in range(H)]

count = 0
for rows in range(1 << H):
    for cols in range(1 << W):
        black = 0
        for i in range(H):
            for j in range(W):
                if not rows >> i & 1 and not cols >> j & 1 and c[i][j] == "#":
                    black += 1
        if black == K:
            count += 1
print(count)
```

計算量：O(2^(H+W) × HW)

## 間違えやすいところ

- 1つも選ばない場合も、1通りとして数えます。

## 覚えておきたいこと

行と列が少なければ、**両方の選び方を全部試す**。
