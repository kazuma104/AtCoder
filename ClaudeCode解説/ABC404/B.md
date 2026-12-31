# ABC404 B - Grid Rotation

[問題ページ](https://atcoder.jp/contests/abc404/tasks/abc404_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：4つの向きを試す**

## 問題の要約

N×N の白黒のマス目 S を T と同じにします。「1 マスの色を変える」「全体を右に 90 度回す」がそれぞれ 1 回です。最小の回数を求めてください。

- N ≤ 100

## 考え方

回す回数は 0〜3 だけ考えれば十分です（4 回でもとにもどる）。r 回回した後、違うマスの個数だけ色を変えるので、`r + 違うマスの数` の最小が答えです。

## 小さい例で確認

入力
```text
2
##
..
.#
.#
```

出力
```text
1
```

右に 1 回回すと、上の行が右の列に移って T と同じになります。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
T = [input() for _ in range(N)]
best = 10 ** 9
for r in range(4):
    diff = sum(a != b for x, y in zip(S, T) for a, b in zip(x, y))
    best = min(best, r + diff)
    S = list(zip(*S[::-1]))
print(best)
```

計算量：O(N²)

## 間違えやすいところ

- 途中で回しても先に回しても、合計の回数は同じです。

## 覚えておきたいこと

90 度の回転は `zip(*S[::-1])`。
