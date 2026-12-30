# ABC331 D - Tile Pattern

[問題ページ](https://atcoder.jp/contests/abc331/tasks/abc331_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：繰り返しの模様の累積和**

## 問題の要約

10^9 四方のマスに、N×N の模様が繰り返し並んでいます。長方形の範囲の黒いマスの個数を答える質問に、Q 回答えてください。

- N ≤ 1000、Q ≤ 2×10^5

## 考え方

`count(x, y)` = 上から x 行、左から y 列の中の黒の個数、とします。すると、長方形の中の個数は、いつもの累積和と同じで、

```
count(C+1, D+1) − count(A, D+1) − count(C+1, B) + count(A, B)
```

です。

### count(x, y)

`x = N × p + a`、`y = N × q + b` とします（a, b は余り）。模様の1枚分の累積和を `S` とすると、

- 丸ごとの模様が p × q 枚：`p q S[N][N]`
- 右のはし：`p × S[N][b]`
- 下のはし：`q × S[a][N]`
- 右下の角：`S[a][b]`

の合計です。numpy で、全部の質問をまとめて計算します。

## 小さい例で確認

入力
```text
3 2
WWB
BBW
WBW
1 2 3 4
0 3 4 5
```

出力
```text
4
7
```

公式の例と同じです。

## コード

```python
import sys
import numpy as np

data = sys.stdin.buffer.read().split()
N, Q = int(data[0]), int(data[1])
black = np.array([list(s) for s in data[2:2 + N]]) == ord("B")
S = np.zeros((N + 1, N + 1), dtype=np.int64)
S[1:, 1:] = black.cumsum(axis=0).cumsum(axis=1)
A, B, C, D = np.array(data[2 + N:], dtype=np.int64).reshape(Q, 4).T


def count(x, y):
    p, a = np.divmod(x, N)
    q, b = np.divmod(y, N)
    return p * q * S[N, N] + p * S[N, b] + q * S[a, N] + S[a, b]


ans = count(C + 1, D + 1) - count(A, D + 1) - count(C + 1, B) + count(A, B)
print("\n".join(map(str, ans.tolist())))
```

計算量：O(N² + Q)

## 間違えやすいところ

- 右下のマス (C, D) も含むので、+1 します。

## 覚えておきたいこと

繰り返しの模様は、**丸ごとの枚数と、はみ出した部分**に分ける。
