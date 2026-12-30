# ABC289 E - Swap Places

[問題ページ](https://atcoder.jp/contests/abc289/tasks/abc289_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2人の場所の組を1つの頂点と見る**

## 問題の要約

グラフの各頂点は赤か青です。高橋さんが頂点 1、青木さんが頂点 N から始め、同時に隣へ動きます。動いた先の2人の頂点の色は違わなければなりません。2人の場所を入れかえる最小の回数を求めてください（無理なら −1）。

- N, M の合計 ≤ 2000

## 考え方

2人は同時に動くので、「2人の場所の組 (a, b)」を1つの頂点と考えて、**幅優先探索**をします。

- 状態の数：`N²` = 400万
- 移動の数：a の隣と b の隣の全部の組 → 合計で `(2M)²` = 1600万

これなら計算できます。

(1, N) から始めて、(N, 1) に着くまでの距離を求めます。移動先の色が同じものは除きます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
4 4
0 1 0 1
1 2
2 3
1 3
2 4
```

出力
```text
3
```

高橋さん 1→3→2→4、青木さん 4→2→3→1 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    pos = 1
    for _ in range(data[0]):
        N, M = data[pos], data[pos + 1]
        C = data[pos + 2:pos + 2 + N]
        pos += 2 + N
        # near[v][c] = v の隣で、色が c の頂点
        near = [([], []) for _ in range(N)]
        for _ in range(M):
            u, v = data[pos] - 1, data[pos + 1] - 1
            pos += 2
            near[u][C[v]].append(v)
            near[v][C[u]].append(u)
        dist = [-1] * (N * N)  # 組 (a, b) を a * N + b で表す
        start, goal = N - 1, (N - 1) * N
        dist[start] = 0
        queue = [start]
        for s in queue:
            a, b = divmod(s, N)
            d = dist[s] + 1
            for c in (0, 1):
                others = near[b][1 - c]
                for x in near[a][c]:
                    base = x * N
                    for y in others:
                        if dist[base + y] < 0:
                            dist[base + y] = d
                            queue.append(base + y)
            if dist[goal] >= 0:
                break
        print(dist[goal])


main()
```

計算量：O(N² + M²)

## 間違えやすいところ

- 頂点 1 と N の色が同じだと、最後の状態になれないので、答えは −1 です（探索すれば自然にそうなる）。

## 覚えておきたいこと

2人が同時に動くなら、**2人の場所の組**を1つの状態にする。
