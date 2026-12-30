# ABC272 D - Root M Leaper

[問題ページ](https://atcoder.jp/contests/abc272/tasks/abc272_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：動ける向きを先に全部求める**

## 問題の要約

N×N のマスの (1,1) に駒があり、距離がちょうど √M のマスへ1回で動けます。全部のマスについて、着くまでの最小の回数を求めてください（無理なら −1）。

- N ≤ 400、M ≤ 10^6

## 考え方

駒の動きは、`di² + dj² = M` となる (di, dj) です。盤の大きさより大きく動くことはないので、di, dj は −(N−1)〜N−1 の範囲だけ調べればよく、最初に全部求めておきます。

`di² + dj² = M` を満たす組はとても少ない（多くても100個くらい）です。

後は、普通の**幅優先探索（BFS）**です。マスは16万個なので、合計の計算は多くありません。

## 小さい例で確認

入力
```text
3 1
```

出力
```text
0 1 2
1 2 3
2 3 4
```

上下左右に1マスずつ動けます。

## コード

```python
def main():
    N, M = map(int, input().split())
    squares = {i * i: i for i in range(N)}
    moves = []
    for i in range(N):
        j = squares.get(M - i * i)
        if j is not None:
            moves += {(i, j), (-i, j), (i, -j), (-i, -j)}
    dist = [[-1] * N for _ in range(N)]
    dist[0][0] = 0
    queue = [(0, 0)]
    for i, j in queue:
        d = dist[i][j] + 1
        for di, dj in moves:
            x, y = i + di, j + dj
            if 0 <= x < N and 0 <= y < N and dist[x][y] < 0:
                dist[x][y] = d
                queue.append((x, y))
    for row in dist:
        print(*row)


main()
```

計算量：O(N² × 動きの数)

## 間違えやすいところ

- 距離をルートで計算すると誤差が出ます。2乗のままくらべます。

## 覚えておきたいこと

変わった動きの最短も**BFS**。動ける向きを先に全部求めておく。
