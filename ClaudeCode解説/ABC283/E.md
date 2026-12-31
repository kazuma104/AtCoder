# ABC283 E - Don't Isolate Elements

[問題ページ](https://atcoder.jp/contests/abc283/tasks/abc283_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前の行と今の行の反転を状態にする**

## 問題の要約

0 と 1 の行列があります。行を選んで、0 と 1 を全部逆にする操作ができます。どのマスも、上下左右に同じ値のマスが少なくとも1つあるようにする最小の回数を求めてください（無理なら −1）。

- H, W ≤ 1000

## 考え方

同じ行を2回反転するのはむだなので、行ごとに「反転する・しない」を決めます。

行 i のマスが孤立するかは、行 i−1, i, i+1 の3行だけで決まります。だから、状態を

```
dp[行 i−1 を反転したか][行 i を反転したか] = 最小の回数
```

として、次の行 i+1 の反転を決めるときに、行 i に孤立したマスがないかを確かめます。

### 速く確かめる

1行を、1つの大きな整数（1ビットが1マス）で表します。Python の整数なら、XOR 1回で1行分を計算できます。

「左と同じ」「右と同じ」「上と同じ」「下と同じ」のビットを全部 OR して、全部 1 になれば、孤立したマスはありません。

## 小さい例で確認

入力
```text
3 3
1 1 0
1 0 1
1 0 0
```

出力
```text
1
```

1行目を反転すると、0 0 1 / 1 0 1 / 1 0 0 になります。

## コード

```python
def main():
    H, W = map(int, input().split())
    full = (1 << W) - 1
    rows = []
    for _ in range(H):
        x = int(input().replace(" ", ""), 2)
        rows.append((x, x ^ full))  # そのまま、反転

    def ok(up, x, down):  # x の行に孤立したマスがないか
        differ = x ^ (x >> 1)  # 左隣と違うビット
        same = ~differ & (full >> 1)  # 左隣と同じ
        same |= same << 1  # 右隣と同じ
        if up is not None:
            same |= ~(x ^ up)
        if down is not None:
            same |= ~(x ^ down)
        return same & full == full

    INF = 10**9
    dp = {(None, 0): 0, (None, 1): 1}
    for i in range(1, H + 1):
        new = {}
        for (a, b), cost in dp.items():
            up = None if a is None else rows[i - 2][a]
            for c in ((0, 1) if i < H else (None,)):
                down = None if c is None else rows[i][c]
                if ok(up, rows[i - 1][b], down):
                    t = cost + (c or 0)
                    if t < new.get((b, c), INF):
                        new[b, c] = t
        dp = new
    print(min(dp.values(), default=-1))


main()
```

計算量：O(HW ÷ 64)

## 間違えやすいところ

- 最初の行には上がなく、最後の行には下がありません。最後の行も忘れずに確かめます。

## 覚えておきたいこと

「上下の行で決まる」条件は、**続いた2行の様子**を状態にして、3行目を決めるときに確かめる。
