# ABC170 F - Pond Skater

[問題ページ](https://atcoder.jp/contests/abc170/tasks/abc170_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：途中で止まるBFS**

## 問題の要約

池のマス目を、1回の水かきで上下左右のどれかへ1〜K マス進みます。蓮の葉は通れません。目的地までの最小の回数を求めてください。

- H × W ≤ 10^6

## 考え方

普通の BFS で、1つのマスから4方向に K マスずつ調べると、最悪で `10^6 × 4 × 10^6` 回になってしまいます。そこで、**途中で調べるのをやめる**工夫をします。

今のマスまでの回数を d とします。ある方向に進んで、次のマスの記録が、

- まだない → `d + 1` を記録して、続ける
- `d + 1` → 記録は変えずに、続ける
- **d 以下** → ここでやめる。そのマスから同じ方向に進んだ方が、もっと遠くへ、同じ回数以下で行けるから

こうすると、どのマスも、1つの方向について少しの回数しか見られず、全体で約 4HW 回ほどになります。

マス目は、外側に壁を付けた1本のリストにすると速くなります。CPython では時間がぎりぎりになることがあるので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
1 5 2
1 1 1 5
.....
```

出力
```text
2
```

2マスずつ、2回で着きます。

## コード

```python
import sys
input = sys.stdin.readline

H, W, K = map(int, input().split())
x1, y1, x2, y2 = map(int, input().split())
WIDTH = W + 2
INF = 10**9

# 蓮の葉と外側は -1（いつも「d 以下」なので止まる）
dist = [-1] * WIDTH
for _ in range(H):
    dist.append(-1)
    dist += [INF if c == "." else -1 for c in input().strip()]
    dist.append(-1)
dist += [-1] * WIDTH

start = x1 * WIDTH + y1
goal = x2 * WIDTH + y2
dist[start] = 0
now = [start]
d = 0
while now and dist[goal] == INF:
    d += 1
    following = []
    for v in now:
        for step in (1, -1, WIDTH, -WIDTH):
            u = v
            for _ in range(K):
                u += step
                if dist[u] < d:
                    break
                if dist[u] == INF:
                    dist[u] = d
                    following.append(u)
    now = following
print(dist[goal] if dist[goal] != INF else -1)
```

計算量：O(HW) ほど

## 間違えやすいところ

- 記録が `d + 1` のマスで止まってはいけません。その先に、まだ行っていないマスがあることがあります。

## 覚えておきたいこと

遠くまで進める BFS は、**「もっと良いマス」に当たったら止まる**。
