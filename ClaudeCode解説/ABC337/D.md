# ABC337 D - Cheating Gomoku Narabe

[問題ページ](https://atcoder.jp/contests/abc337/tasks/abc337_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さ K の窓の中の、x と . を数える**

## 問題の要約

H×W のマスに `o`, `x`, `.` が書かれています。`.` を `o` に変えて、縦か横に K 個連続の `o` を作るとき、変える個数の最小を求めてください（できなければ −1）。

- H × W ≤ 2×10^5

## 考え方

横1列について考えます。連続する K 個のマス（窓）を選んだとき、

- `x` が1つでもあれば、できない
- なければ、`.` の個数だけ変えればよい

です。窓を1マスずつ右に動かし、入る文字と出る文字だけを見て、`x` と `.` の個数を更新します。

縦も、マスを**転置**（縦横を入れかえ）して、同じ関数で調べます。

## 小さい例で確認

入力
```text
3 4 3
xo.x
..o.
xx.o
```

出力
```text
2
```

2行目の「..o」や「.o.」で2回です。

## コード

```python
H, W, K = map(int, input().split())
S = [input() for _ in range(H)]
INF = 10**9
best = INF


def check(line):
    global best
    x = dot = 0
    for i, c in enumerate(line):
        x += c == "x"
        dot += c == "."
        if i >= K:
            x -= line[i - K] == "x"
            dot -= line[i - K] == "."
        if i >= K - 1 and x == 0 and dot < best:
            best = dot


for row in S:
    check(row)
for column in zip(*S):
    check(column)
print(best if best < INF else -1)
```

計算量：O(HW)

## 間違えやすいところ

- 縦か横のどちらかは、K より短いことがあります。そのときは、窓が1つもありません。

## 覚えておきたいこと

「連続 K 個」は、**窓を1つずつ動かして**、出入りだけを数える。
