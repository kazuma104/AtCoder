# ABC420 D - Toggle Maze

[問題ページ](https://atcoder.jp/contests/abc420/tasks/abc420_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「場所と、ドアの状態」で幅優先探索**

## 問題の要約

マス目に、開いたドア、閉じたドア、スイッチがあります。スイッチのマスに入るたびに、全部のドアの開閉が逆になります。スタートからゴールまでの最小の移動回数を求めてください（できなければ −1）。

- H, W ≤ 500

## 考え方

同じマスにいても、ドアの状態が違えば、行ける所が違います。だから、「(マス, スイッチを踏んだ回数の偶奇)」を1つの場所と考えて、**幅優先探索**をします。場所の数は `500 × 500 × 2` = 50万です。

- 偶奇が 0 のとき：`o` は通れて、`x` は通れない
- 偶奇が 1 のとき：`x` は通れて、`o` は通れない
- `?` に入ったら、偶奇が変わる

実装では、偶奇ごとに「入れるマスの表」を作っておきます。

## 小さい例で確認

入力
```text
3 5
S.x?G
..#o#
?...o
```

出力
```text
8
```

左下のスイッチを踏んで、x のドアを開けてから進みます。

## コード

```python
def main():
    H, W = map(int, input().split())
    w = W + 1
    grid = "".join(input() + "#" for _ in range(H)) + "#" * w
    size = len(grid)
    # 場所の番号 = マス + 偶奇 * size
    can = [c not in "#x" for c in grid] + [c not in "#o" for c in grid]
    start, goal = grid.index("S"), grid.index("G")
    dist = [-1] * (2 * size)
    dist[start] = 0
    queue = [start]
    for s in queue:
        p = s // size * size
        v = s - p
        if v == goal:
            print(dist[s])
            return
        for u in (v - 1, v + 1, v - w, v + w):
            if can[u + p] if u >= 0 else False:
                t = u + (size - p if grid[u] == "?" else p)
                if dist[t] < 0:
                    dist[t] = dist[s] + 1
                    queue.append(t)
    print(-1)


main()
```

計算量：O(HW)

## 間違えやすいところ

- スイッチを踏んだ後、もう一度踏むと、元にもどります。

## 覚えておきたいこと

マス目の状態が変わる迷路は、**(場所, 状態) を頂点にした幅優先探索**。
