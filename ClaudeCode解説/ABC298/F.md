# ABC298 F - Rook Score

[問題ページ](https://atcoder.jp/contests/abc298/tasks/abc298_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：交わるマスに数があるときだけ引く**

## 問題の要約

10^9×10^9 のマスの N 個に数が書かれています。1つのマス (R, C) を選び、同じ行と同じ列にある数の合計を最大にしてください。

- N ≤ 2×10^5

## 考え方

行の合計を `row[r]`、列の合計を `col[c]` とすると、(r, c) を選んだときの合計は、

```
row[r] + col[c] − （(r, c) に書かれた数。なければ 0）
```

です。

### 行を決めて、良い列を探す

行 r を決めて、列を**合計の大きい順**に試します。

- (r, c) に数がなければ、`row[r] + col[c]` が答えの候補。これより後の列は合計が小さいので、もう試さなくてよい
- (r, c) に数があれば、引いた値を候補にして、次の列も試す

「数がある」に当たるのは、全部の行を合わせて N 回までなので、全体で O(N) 回しか試しません。

## 小さい例で確認

入力
```text
4
1 1 2
1 2 9
2 1 8
3 2 3
```

出力
```text
20
```

(1, 1) を選ぶと、行が 11、列が 10 で、2 が重なるので 19、(2, 2) を選ぶと 8 + 12 = 20 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    row, col, cell = {}, {}, {}
    for i in range(1, len(data), 3):
        r, c, x = data[i:i + 3]
        row[r] = row.get(r, 0) + x
        col[c] = col.get(c, 0) + x
        cell[r, c] = x
    columns = sorted(col.items(), key=lambda t: -t[1])
    ans = 0
    for r, s in row.items():
        for c, t in columns:
            x = cell.get((r, c), 0)
            ans = max(ans, s + t - x)
            if x == 0:
                break
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 数の書かれていないマスを選んでもよいです。

## 覚えておきたいこと

「ほとんどの組で引かなくてよい」なら、**大きい順に試して、引かなくてよい所で止める**。
