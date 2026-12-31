# ABC213 E - Stronger Takahashi

[問題ページ](https://atcoder.jp/contests/abc213/tasks/abc213_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0-1 BFS**

## 問題の要約

マス目の左上から右下へ進みます。1回のパンチで、好きな 2×2 の塀を壊せます。最小のパンチの回数を求めてください。

- H, W ≤ 500

## 考え方

今いるマスからできることは2つです。

- 隣の道へ進む → パンチ 0 回
- パンチを1回 → 今のマスを中心とした **5×5 のうち、四隅を除いたマス**のどこへでも行ける（隣のマスを含む 2×2 を壊せばよい）

移動のコストが 0 か 1 だけなので、**0-1 BFS** を使います。両端から出し入れできるキュー（deque）で、

- コスト 0 の移動 → **前**に入れる
- コスト 1 の移動 → **後ろ**に入れる

とすれば、いつも近い順に取り出せます。

1マスから最大20マスを調べるので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
3 4
.##.
####
###.
```

出力
```text
2
```

左上から1回で2つ先まで行け、右下まで2回必要です。

## コード

```python
import sys
from collections import deque


def main():
    H, W = map(int, sys.stdin.readline().split())
    # 外側を2マス分の壁で囲んで、1列に並べる
    WIDTH = W + 4
    open_ = [False] * (WIDTH * 2)
    inside = [False] * (WIDTH * 2)
    for _ in range(H):
        row = sys.stdin.readline().strip()
        open_ += [False, False] + [c == "." for c in row] + [False, False]
        inside += [False, False] + [True] * W + [False, False]
    open_ += [False] * (WIDTH * 2)
    inside += [False] * (WIDTH * 2)

    punch = [a * WIDTH + b for a in range(-2, 3) for b in range(-2, 3)
             if abs(a) + abs(b) < 4 and (a, b) != (0, 0)]
    INF = 10**9
    dist = [INF if x else -1 for x in inside]  # 外側には行かない
    start = 2 * WIDTH + 2
    goal = (H + 1) * WIDTH + W + 1
    dist[start] = 0
    done = [False] * len(dist)
    queue = deque([start])
    while queue:
        v = queue.popleft()
        if done[v]:
            continue
        done[v] = True
        d = dist[v]
        if v == goal:
            print(d)
            return
        for to in (v - 1, v + 1, v - WIDTH, v + WIDTH):
            if open_[to] and dist[to] > d:
                dist[to] = d
                queue.appendleft(to)
        for step in punch:
            if dist[v + step] > d + 1:
                dist[v + step] = d + 1
                queue.append(v + step)


main()
```

計算量：O(20 × HW)

## 間違えやすいところ

- 1回のパンチで、斜めに2つずつ離れた四隅のマスには行けません。

## 覚えておきたいこと

コストが 0 と 1 だけなら、**0 は前、1 は後ろ**に入れる 0-1 BFS。
