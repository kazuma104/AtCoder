# ABC339 D - Synchronized Players

[問題ページ](https://atcoder.jp/contests/abc339/tasks/abc339_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2人の位置の組を状態にする**

## 問題の要約

N×N のマスに、障害物と2人のプレイヤーがいます。方向を1つ選ぶと、2人とも同じ方向に動こうとします（壁や障害物なら動かない）。2人を同じマスに集める最小の回数を求めてください（できなければ −1）。

- N ≤ 60

## 考え方

状態は、「1人目の場所、2人目の場所」の組です。場所は 3600 か所なので、組は約1296万個です。1回の操作で4つの状態に進むので、**幅優先探索**で調べられます。

速くするために、

- マスごと・方向ごとの行き先を、先に表にしておく
- 2人の位置を、1つの整数 `（1人目）× N² + （2人目）` で表す

とします。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
....#
#..#.
.P...
..P..
....#
```

出力
```text
3
```

公式の例と同じです。

## コード

```python
def main():
    N = int(input())
    S = "".join(input() for _ in range(N))
    size = N * N
    go = []  # go[方向][マス] = 行き先
    for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        table = []
        for i in range(N):
            for j in range(N):
                a, b = i + di, j + dj
                if 0 <= a < N and 0 <= b < N and S[a * N + b] != "#":
                    table.append(a * N + b)
                else:
                    table.append(i * N + j)
        go.append(table)
    p = S.index("P")
    q = S.index("P", p + 1)
    seen = bytearray(size * size)
    seen[p * size + q] = 1
    now = [p * size + q]
    step = 0
    while now:
        step += 1
        nxt = []
        for s in now:
            p, q = divmod(s, size)
            for table in go:
                a, b = table[p], table[q]
                if a == b:
                    print(step)
                    return
                t = a * size + b
                if not seen[t]:
                    seen[t] = 1
                    nxt.append(t)
        now = nxt
    print(-1)


main()
```

計算量：O(N^4)

## 間違えやすいところ

- 片方だけが壁で止まることで、2人の間の距離が変わります。

## 覚えておきたいこと

2つのものが同時に動くなら、**位置の組**を1つの状態にする。
