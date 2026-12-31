# ABC285 G - Tatami

[問題ページ](https://atcoder.jp/contests/abc285/tasks/abc285_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：片側ずつマッチングを調べる**

## 問題の要約

H×W のマスを、1×1 と 1×2（回転可）のタイルで敷き詰めます。「1」のマスは 1×1、「2」のマスは 1×2 で覆い、「?」はどちらでもよいとき、敷き詰められるか判定してください。

- H, W ≤ 300

## 考え方

「2」のマスを全部、隣の「2」か「?」のマスと組にできれば、残りは 1×1 で埋められます。

マスを市松模様（白と黒）に塗ると、組になる2マスは必ず白と黒なので、**二部グラフのマッチング**です。ただし、「2」は必ず組にし、「?」は組にしてもしなくてもよい、という少し変わった条件です。

### 片側ずつでよい

二部グラフには、次の便利な性質があります。

> 「黒の 2 を全部組にできる」かつ「白の 2 を全部組にできる」なら、両方を同時に満たす組み方もある。

（2つの組み方を重ねると、一本道か輪になり、それぞれで都合のよい方を選べるから。）

だから、次の2つを別々に調べればよいです。

- 黒の「2」を全部、隣の白の「2」か「?」と組にできるか
- 白の「2」を全部、隣の黒の「2」か「?」と組にできるか

最大マッチングは、**ホップクロフト・カープ法**で速く求めます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 2
2?
12
```

出力
```text
No
```

左上の 2 と右下の 2 が、どちらも右上の ? と組になる必要があり、片方が余ります。

## コード

```python
def main():
    H, W = map(int, input().split())
    # 周りを 1 で囲んで、1 列に並べる
    grid = "1" * (W + 2)
    for _ in range(H):
        grid += "1" + input() + "1"
    grid += "1" * (W + 2)
    size = len(grid)
    color = [(i // (W + 2) + i % (W + 2)) % 2 for i in range(size)]
    moves = (-1, 1, -W - 2, W + 2)

    def possible(side):  # side の色の「2」を、全部組にできるか
        starts = [i for i in range(size) if grid[i] == "2" and color[i] == side]
        graph = {i: [i + d for d in moves if grid[i + d] != "1"] for i in starts}
        mate = [-1] * size  # 相手のマス
        while True:
            level = [-1] * size
            queue = [i for i in starts if mate[i] < 0]
            if not queue:
                return True
            free = queue[:]
            for i in queue:
                level[i] = 0
            for i in queue:
                for j in graph[i]:
                    k = mate[j]
                    if k >= 0 and level[k] < 0:
                        level[k] = level[i] + 1
                        queue.append(k)
            pointer = dict.fromkeys(queue, 0)
            changed = False
            for s in free:
                path = [s]
                while path:
                    i = path[-1]
                    if pointer[i] == len(graph[i]):
                        path.pop()
                        if path:
                            pointer[path[-1]] += 1
                        continue
                    k = mate[graph[i][pointer[i]]]
                    if k < 0:  # 空いている相手が見つかった
                        for x in path:
                            y = graph[x][pointer[x]]
                            mate[x] = y
                            mate[y] = x
                        changed = True
                        break
                    if level[k] == level[i] + 1:
                        path.append(k)
                    else:
                        pointer[i] += 1
            if not changed:
                return False

    print("Yes" if possible(0) and possible(1) else "No")


main()
```

計算量：O(HW√(HW))

## 間違えやすいところ

- 「?」同士を組にする必要はありません（1×1 を2枚置けばよい）。

## 覚えておきたいこと

「必ず組にする頂点」が両側にあるときは、**片側ずつ別々に**調べればよい。
