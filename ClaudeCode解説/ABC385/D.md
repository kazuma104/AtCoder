# ABC385 D - Santa Claus 2

[問題ページ](https://atcoder.jp/contests/abc385/tasks/abc385_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：通った家を飛ばしながら進む**

## 問題の要約

平面に N 軒の家があります。サンタが、上下左右の M 回の移動をします。最後の場所と、通った家の数（同じ家は1回）を答えてください。

- N, M ≤ 2×10^5

## 考え方

縦の移動では、x が同じ家だけが関係します。だから、`x → その x の家の y を並べた列` と、`y → その y の家の x を並べた列` を作っておきます。移動の範囲に入る家は、**二分探索**で見つかります。

ただし、同じ道を何回も往復すると、同じ家を何回も見ることになります。そこで、一度通った家は、次から飛ばすようにします。

列の中の「この場所から右で、まだ見ていない最初の家」を **UnionFind** のように覚えます。家を見たら、1つ右を指すようにします。これで、列ごとに、家を見る回数は1回ずつになります。

横の列で見た家が、縦の列ではまだ残っていることもありますが、集合に入れて数えるので、2回数えることはありません。

## 小さい例で確認

入力
```text
3 4
3 2
2 2
3 3
2 1
L 2
D 1
R 1
U 2
```

出力
```text
2 3 2
```

(2,2) と (2,1) を通ります。

## コード

```python
import sys
from bisect import bisect_left


def main():
    data = sys.stdin.read().split()
    N, M, x, y = map(int, data[:4])
    column, row = {}, {}  # x -> [(y, 家の番号)]、y -> [(x, 家の番号)]
    for i in range(N):
        a, b = int(data[4 + 2 * i]), int(data[5 + 2 * i])
        column.setdefault(a, []).append((b, i))
        row.setdefault(b, []).append((a, i))
    for table in (column, row):
        for key, line in table.items():
            line.sort()
            # (座標, 家の番号, まだ見ていない次の場所)
            table[key] = ([p for p, i in line], [i for p, i in line], list(range(len(line) + 1)))
    seen = [False] * N

    def visit(line, low, high):
        if line is None:
            return
        place, house, after = line
        k = bisect_left(place, low)
        while True:
            while after[k] != k:  # 見た家を飛ばす
                after[k] = after[after[k]]
                k = after[k]
            if k == len(place) or place[k] > high:
                return
            seen[house[k]] = True
            after[k] = k + 1

    p = 4 + 2 * N
    for i in range(p, p + 2 * M, 2):
        d, c = data[i], int(data[i + 1])
        if d == "U":
            visit(column.get(x), y, y + c)
            y += c
        elif d == "D":
            visit(column.get(x), y - c, y)
            y -= c
        elif d == "L":
            visit(row.get(y), x - c, x)
            x -= c
        else:
            visit(row.get(y), x, x + c)
            x += c
    print(x, y, sum(seen))


main()
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 見た家を飛ばさないと、往復で N × M 回になります。

## 覚えておきたいこと

「一度見たら、もう見なくてよい」ものは、**次の場所へつないで飛ばす**。
