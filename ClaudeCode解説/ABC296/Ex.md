# ABC296 Ex - Unite

[問題ページ](https://atcoder.jp/contests/abc296/tasks/abc296_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1行のつながり方を状態にする**

## 問題の要約

N×M のマスに黒と白があります。白を何マスか黒に塗り、黒を全部つなげます。新しく塗るマスの最小の個数を求めてください。

- N ≤ 100、M ≤ 7

## 考え方

幅が7しかないので、上から1行ずつ決めていきます。

### 状態

今の行の、

- どのマスが黒か
- 黒のマスのうち、どれとどれが（上の方を通って）**つながっているか**

だけを覚えます。例えば `(1, 0, 2, 2, 0, 1, 0)` は、「1番目と6番目が同じグループ、3番目と4番目が別のグループ」を表します。

### 次の行へ

次の行の黒の並び（`2^7` = 128 通り。もともと黒のマスは必ず含む）を決めて、

- 上下で黒が続いていれば、つなげる
- 横に黒が続いていれば、つなげる

を行います。前の行のグループのうち、次の行と**つながらないもの**があれば、もう二度とつながらないので、その選び方はだめです。

同じ「状態と並び」の計算は何度も出てくるので、結果を覚えておきます（メモ化）。

一番上の黒の行から、一番下の黒の行までを見ればよいです（その外側を通っても得をしない）。最後の行で、グループが1つなら完成です。

## 小さい例で確認

入力
```text
3 3
#.#
...
.#.
```

出力
```text
2
```

1行目の真ん中と、2行目の真ん中を塗ります。

## コード

```python
from functools import lru_cache


def main():
    N, M = map(int, input().split())
    rows = [input() for _ in range(N)]
    rows = [int(r.replace("#", "1").replace(".", "0"), 2) for r in rows]
    while rows[0] == 0:
        rows.pop(0)
    while rows[-1] == 0:
        rows.pop()

    @lru_cache(maxsize=None)
    def move(state, black):  # 次の行の並びを black にしたときの状態
        parent = list(range(M + 8))  # 0〜M-1 は新しいマス、M+g は前のグループ g

        def find(v):
            while parent[v] != v:
                v = parent[v]
            return v

        for j in range(M):
            if black >> j & 1:
                if state[j]:
                    parent[find(j)] = find(M + state[j])
                if j > 0 and black >> (j - 1) & 1:
                    parent[find(j)] = find(j - 1)
        name = {}
        new = tuple(
            name.setdefault(find(j), len(name) + 1) if black >> j & 1 else 0 for j in range(M)
        )
        for g in state:
            if g and find(M + g) not in name:
                return None  # つながらなくなったグループがある
        return new

    choices = [[b for b in range(1 << M) if b & r == r] for r in rows]
    dp = {}
    for b in choices[0]:
        dp[move((0,) * M, b)] = bin(b ^ rows[0]).count("1")
    for r, choice in zip(rows[1:], choices[1:]):
        costs = [(b, bin(b ^ r).count("1")) for b in choice]
        new = {}
        for state, total in dp.items():
            for b, cost in costs:
                to = move(state, b)
                if to is not None and total + cost < new.get(to, 10**9):
                    new[to] = total + cost
        dp = new
    print(min(cost for state, cost in dp.items() if max(state) == 1))


main()
```

計算量：O(N × 状態の数 × 2^M)

## 間違えやすいところ

- グループの番号は、左から出てくる順に付け直します。そうしないと、同じ状態が別のものに見えてしまいます。

## 覚えておきたいこと

細長い盤の「全部つなげる」問題は、**1行のつながり方を状態にする DP**（連結性 DP）。
