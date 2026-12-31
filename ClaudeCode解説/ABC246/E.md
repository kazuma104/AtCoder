# ABC246 E - Bishop 2

[問題ページ](https://atcoder.jp/contests/abc246/tasks/abc246_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：マスごとに一度だけ通るBFS**

## 問題の要約

N×N の盤で、ビショップ（ななめに好きなだけ進める駒）を A から B へ動かす最小の手数を求めてください。`#` には入れず、飛び越えられません（無理なら −1）。

- N ≤ 1500

## 考え方

マスを頂点とした**幅優先探索（BFS）**です。マスは225万個あり、1手で最大1500マス進めるので、そのままだと遅くなります。

### 途中でやめる

距離 d のマスから1つの方向に進んでいくとき、

- まだ着いていないマス → 距離 d+1 にする
- 距離が d+1 のマス → そのまま通り過ぎる
- 距離が **d 以下**のマス → そこでやめる（そのマスからも、同じ方向に進んでいるはずだから）

こうすると、同じ線の上を何度も通ることがほとんどなくなります。

盤のまわりを `#` で囲んでおくと、はみ出しの確認がいりません。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
1 1
4 2
....
....
....
....
```

出力
```text
2
```

(1,1) → (3,3) → (4,2) です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    ax, ay, bx, by = map(int, data[1:5])
    W = N + 2
    INF = 10**9
    dist = [0] * W  # 壁は 0（いつも「d 以下」なので止まる）
    for row in data[5:]:
        dist.append(0)
        dist += [INF if c == "." else 0 for c in row]
        dist.append(0)
    dist += [0] * W

    goal = bx * W + by
    now = [ax * W + ay]
    dist[now[0]] = 0
    d = 0
    while now and dist[goal] == INF:
        d += 1
        following = []
        for v in now:
            for step in (W + 1, W - 1, -W + 1, -W - 1):
                to = v + step
                while dist[to] >= d:
                    if dist[to] > d:  # まだ着いていない
                        dist[to] = d
                        following.append(to)
                    to += step
        now = following
    print(dist[goal] if dist[goal] < INF else -1)


main()
```

計算量：O(N²) くらい

## 間違えやすいところ

- 縦横の色が違うマスには、絶対に着けません（市松模様）。このとき −1 です。

## 覚えておきたいこと

「好きなだけ進める」BFS は、**もう近い距離で着いているマスで止まる**と速い。
