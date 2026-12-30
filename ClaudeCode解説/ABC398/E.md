# ABC398 E - Tree Game

[問題ページ](https://atcoder.jp/contests/abc398/tasks/abc398_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：加えられる辺の数は、最初から決まっている**

## 問題の要約

（インタラクティブ）木があります。2人が交互に、「奇数の長さの輪ができない」ように、新しい辺を1本ずつ加えます。加えられなくなった方が負けです。先手か後手を選んで、勝ってください。

- N ≤ 100

## 考え方

奇数の長さの輪がないグラフは、頂点を**2色**に塗り分けられるグラフ（二部グラフ）です。木はつながっているので、塗り分け方は1通りに決まります。

加えてよいのは、**色が違う2点**を結ぶ、まだない辺だけです。どの辺を加えても、塗り分けは変わらないので、残りの辺の数は、毎回ちょうど1減ります。

だから、最初に加えられる辺の数は `（白の数） × （黒の数） − (N − 1)` で、これが

- 奇数なら、先手が最後の辺を加えて勝つ → `First`
- 偶数なら、後手が勝つ → `Second`

自分の番では、残っている辺のどれを選んでもかまいません。

## 小さい例で確認

入力
```text
（インタラクティブのため省略）
```

出力
```text
（省略）
```

1−2−3−4 の木なら、加えられるのは (1, 4) だけなので、先手が勝ちます。

## コード

```python
N = int(input())
graph = [[] for _ in range(N + 1)]
rest = set()  # 加えられる辺
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
color = [-1] * (N + 1)
color[1] = 0
queue = [1]
for v in queue:
    for u in graph[v]:
        if color[u] < 0:
            color[u] = 1 - color[v]
            queue.append(u)
for i in range(1, N + 1):
    for j in range(i + 1, N + 1):
        if color[i] != color[j] and j not in graph[i]:
            rest.add((i, j))
my_turn = len(rest) % 2 == 1
print("First" if my_turn else "Second", flush=True)
while True:
    if my_turn:
        i, j = rest.pop()
        print(i, j, flush=True)
    else:
        i, j = map(int, input().split())
        if i < 0:
            break
        rest.discard((i, j))
    my_turn = not my_turn
```

計算量：O(N²)

## 間違えやすいところ

- 出力するたびに `flush=True` を付けます。

## 覚えておきたいこと

「奇数の輪がない」は**2色で塗り分けられる**こと。手の数が決まっているゲームは、偶奇だけで勝ちが決まる。
