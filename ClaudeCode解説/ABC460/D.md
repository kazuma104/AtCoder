# ABC460 D - Repeatedly Repainting

[問題ページ](https://atcoder.jp/contests/abc460/tasks/abc460_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：境目からの距離の偶奇で決まる**

## 問題の要約

白黒のマス目に、次の操作を 10^100 回行います。「白いマスは、まわり 8 マスに黒があれば黒になる。黒いマスは白になる」（全部同時）。最後のマス目を求めてください。

- H × W ≤ 10^6

## 考え方

### 動きを調べる

1回目の操作の後、黒いのは、「最初に白で、黒の隣だったマス」（**境目のマス**）だけです。

ここから、黒が波のように広がります。境目のマスからの距離（8方向）が f のマスは、`f + 1` 回目に初めて黒くなります。

その後は、1回ごとに、白と黒をくり返します。距離 f のマスには、必ず距離が 1 違う隣のマスがあり、自分が白のときに、そのマスが黒いからです。

だから、距離 f のマスが黒いのは、`f + 1` 回目、`f + 3` 回目、… です。10^100 は偶数なので、**f が奇数のマスが黒**になります。

境目のマスがないとき（全部白、または全部黒）は、最後は全部白です。

### 計算

境目のマスを全部出発点にして、**幅優先探索**で距離を求めます。まわりに壁の枠を付けておくと、はみ出しを調べなくて済みます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1 5
#....
```

出力
```text
#.#.#
```

境目は 2 番目のマスで、距離は 1, 0, 1, 2, 3 です。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    H, W = int(data[0]), int(data[1])
    w = W + 1
    grid = b" " * (w + 1) + b" ".join(data[2:]) + b" " * (w + 1)
    size = len(grid)
    around = (-w - 1, -w, -w + 1, -1, 1, w - 1, w, w + 1)
    distance = [-1] * size
    queue = []
    for v in range(size):
        if grid[v] == 32:
            distance[v] = 0  # 壁
        elif grid[v] == 46:
            for d in around:
                if grid[v + d] == 35:
                    distance[v] = 0
                    queue.append(v)
                    break
    for v in queue:
        for d in around:
            u = v + d
            if distance[u] < 0:
                distance[u] = distance[v] + 1
                queue.append(u)
    for i in range(H):
        p = (i + 1) * w + 1
        print("".join(["#" if distance[v] > 0 and distance[v] & 1 else "." for v in range(p, p + W)]))


main()
```

計算量：O(H W)

## 間違えやすいところ

- 最初の黒いマスからの距離ではありません。黒いマスの内側も、境目からの距離で決まります。

## 覚えておきたいこと

くり返しの問題は、**何回か手で動かして、決まった形**（波と、2回ごとのくり返し）を見つける。
